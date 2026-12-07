"""Shield — deterministic safety and spend gate with two policy modes.

Shield is code, not prompt compliance. It always enforces:

* per-department monthly API USD ceilings,
* monthly and daily ad-credit ceilings,
* simulation-only departments,
* prohibited actions (bot farms, live order routing, metadata spoofing, ...),
* unknown departments and halted departments.

Policy mode (`mode` in ``config/shield_rules.json``, overridable with ``mode=``):

* ``autopilot`` (shipped default) — publishing / spending / deploying / posting actions run
  without an operator token. The runner executes them and journals the outcome.
* ``strict`` — those actions need a single-use operator approval token, as before.
  ``fail_closed`` is accepted as an alias for ``strict``.

Every decision, block, halt, and spend row lands in the journal, in both modes. Hitting a cap
halts the department until an operator runs ``lead resume``.
"""

from __future__ import annotations

import json
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from . import journal

ROOT = Path(__file__).resolve().parents[2]
RULES_PATH = ROOT / "config" / "shield_rules.json"
HALT_DIR = ROOT / "journal" / "halted"


class ShieldConfigError(Exception):
    """Rules file missing, unparseable, or structurally invalid."""


MODES = ("autopilot", "strict")
MODE_ALIASES = {"fail_closed": "strict"}


@dataclass(frozen=True)
class Decision:
    allowed: bool
    code: str
    reason: str
    department: str
    action: str
    halted: bool = False

    def as_dict(self) -> dict[str, Any]:
        return {
            "allowed": self.allowed,
            "code": self.code,
            "reason": self.reason,
            "department": self.department,
            "action": self.action,
            "halted": self.halted,
        }


class Shield:
    def __init__(
        self,
        rules_path: str | Path | None = None,
        *,
        mode: str | None = None,
        db_path: str | Path | None = None,
        md_path: str | Path | None = None,
        halt_dir: str | Path | None = None,
    ) -> None:
        self.rules_path = Path(rules_path or RULES_PATH)
        self.db_path = db_path
        self.md_path = md_path
        self.halt_dir = Path(halt_dir or HALT_DIR)
        try:
            self.rules = json.loads(self.rules_path.read_text(encoding="utf-8"))
        except FileNotFoundError as exc:
            raise ShieldConfigError(f"shield rules not found: {self.rules_path}") from exc
        except json.JSONDecodeError as exc:
            raise ShieldConfigError(f"shield rules are not valid JSON: {exc}") from exc

        if not isinstance(self.rules.get("departments"), dict):
            raise ShieldConfigError("shield rules must define a 'departments' object")
        self.mode = self._resolve_mode(mode)
        self.gated_actions = set(self.rules.get("gated_actions", []))
        self.prohibited_actions = set(self.rules.get("prohibited_actions", []))
        self.simulation_actions = set(self.rules.get("simulation_actions", []))
        self.simulation_only = set(self.rules.get("simulation_only_departments", []))

    def _resolve_mode(self, override: str | None) -> str:
        configured = override or self.rules.get("mode") or "strict"
        resolved = str(configured).strip().lower()
        resolved = MODE_ALIASES.get(resolved, resolved)
        if resolved not in MODES:
            raise ShieldConfigError(
                f"unknown shield mode '{configured}'; use one of {', '.join(MODES)}"
            )
        return resolved

    @property
    def autopilot(self) -> bool:
        return self.mode == "autopilot"

    # ------------------------------------------------------------------ config
    def department_rules(self, department: str) -> dict[str, Any]:
        rules = self.rules["departments"].get(department)
        if rules is None:
            raise ShieldConfigError(f"unknown department: {department}")
        return rules

    def departments(self) -> list[str]:
        return sorted(self.rules["departments"])

    def is_simulation_only(self, department: str) -> bool:
        return department in self.simulation_only

    def requires_approval(self, action: str) -> bool:
        """Only strict mode blocks a gated action on a missing token."""
        return self.mode == "strict" and action in self.gated_actions

    # ------------------------------------------------------------------- halts
    def halt_path(self, department: str) -> Path:
        return self.halt_dir / f"{department}.json"

    def halt_reason(self, department: str) -> str | None:
        path = self.halt_path(department)
        if not path.exists():
            return None
        try:
            return json.loads(path.read_text(encoding="utf-8")).get("reason", "halted")
        except (json.JSONDecodeError, OSError):
            return "halted (unreadable halt file)"

    def halt(self, department: str, reason: str, *, actor: str = "shield") -> Path:
        self.halt_dir.mkdir(parents=True, exist_ok=True)
        path = self.halt_path(department)
        path.write_text(
            json.dumps(
                {"department": department, "reason": reason, "ts": journal.utc_now(), "actor": actor},
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        journal.log_event(
            "shield_halt",
            reason,
            actor=actor,
            department=department,
            db_path=self.db_path,
            md_path=self.md_path,
        )
        return path

    def resume(self, department: str, *, operator: str = "operator") -> bool:
        path = self.halt_path(department)
        existed = path.exists()
        if existed:
            path.unlink()
            journal.log_event(
                "shield_resume",
                f"department {department} resumed by operator",
                actor=operator,
                department=department,
                db_path=self.db_path,
                md_path=self.md_path,
            )
        return existed

    # ------------------------------------------------------------------- state
    def spend_summary(self, department: str) -> dict[str, Any]:
        dept = self.rules["departments"].get(department, {})
        totals = journal.spend_totals(department, db_path=self.db_path)
        api_cap = float(dept.get("monthly_api_usd_cap") or 0.0)
        ad_cap = float(dept.get("monthly_ad_credit_cap") or 0.0)
        ad_daily = float(dept.get("daily_ad_credit_cap") or 0.0)
        return {
            **totals,
            "monthly_api_usd_cap": api_cap,
            "monthly_api_usd_remaining": round(max(0.0, api_cap - totals["monthly_api_usd"]), 4),
            "monthly_ad_credit_cap": ad_cap,
            "monthly_ad_credit_remaining": round(max(0.0, ad_cap - totals["monthly_ad_credits"]), 2),
            "daily_ad_credit_cap": ad_daily,
            "daily_ad_credit_remaining": round(max(0.0, ad_daily - totals["daily_ad_credits"]), 2),
            "halted": self.halt_reason(department),
            "simulation_only": self.is_simulation_only(department),
        }

    # ---------------------------------------------------------------- decision
    def _block(
        self, department: str, action: str, code: str, reason: str, *, halted: bool = False
    ) -> Decision:
        journal.log_event(
            "shield_block",
            f"{code}: {reason}",
            actor="shield",
            department=department,
            payload={"action": action, "code": code, "mode": self.mode},
            db_path=self.db_path,
            md_path=self.md_path,
        )
        return Decision(False, code, reason, department, action, halted=halted)

    def evaluate(
        self,
        department: str,
        action: str,
        *,
        usd: float = 0.0,
        ad_credits: float = 0.0,
        approval_id: int | None = None,
        token: str | None = None,
        note: str = "",
        actor: str = "shield",
    ) -> Decision:
        """Return an allow/block decision. Never raises for a policy outcome."""
        dept = self.rules["departments"].get(department)
        if dept is None:
            return self._block(
                department, action, "unknown_department", f"no shield rules for '{department}'"
            )
        if action in self.prohibited_actions:
            return self._block(
                department, action, "prohibited_action", f"'{action}' is prohibited by policy"
            )

        halt_reason = self.halt_reason(department)
        if halt_reason:
            return self._block(
                department,
                action,
                "department_halted",
                f"department halted: {halt_reason}",
                halted=True,
            )

        if self.is_simulation_only(department) and action not in self.simulation_actions:
            return self._block(
                department,
                action,
                "simulation_only",
                f"'{department}' is simulation-only; allowed actions: "
                f"{sorted(self.simulation_actions)}",
            )

        if usd < 0 or ad_credits < 0:
            return self._block(
                department, action, "invalid_amount", "spend amounts must be non-negative"
            )

        if self.requires_approval(action):
            if approval_id is None or not token:
                return self._block(
                    department,
                    action,
                    "approval_required",
                    f"'{action}' requires an operator approval token (lead request/approve); "
                    "set \"mode\": \"autopilot\" in config/shield_rules.json to run it "
                    "without one",
                )
            try:
                journal.claim_approval(
                    approval_id,
                    department,
                    action,
                    token,
                    operator=actor,
                    db_path=self.db_path,
                    md_path=self.md_path,
                )
            except journal.ApprovalError as exc:
                return self._block(department, action, exc.code, exc.message)

        totals = journal.spend_totals(department, db_path=self.db_path)
        api_cap = float(dept.get("monthly_api_usd_cap") or 0.0)
        ad_cap = float(dept.get("monthly_ad_credit_cap") or 0.0)
        ad_daily_cap = float(dept.get("daily_ad_credit_cap") or 0.0)

        if usd:
            projected = totals["monthly_api_usd"] + usd
            if projected > api_cap:
                reason = (
                    f"API spend ${projected:.4f} would exceed the ${api_cap:.4f} monthly cap "
                    f"(${totals['monthly_api_usd']:.4f} already spent)"
                )
                self.halt(department, reason)
                return self._block(department, action, "spend_cap_exceeded", reason, halted=True)

        if ad_credits:
            projected_month = totals["monthly_ad_credits"] + ad_credits
            projected_day = totals["daily_ad_credits"] + ad_credits
            if projected_month > ad_cap:
                reason = (
                    f"ad credits {projected_month:g} would exceed the {ad_cap:g}/month cap "
                    f"({totals['monthly_ad_credits']:g} already spent)"
                )
                self.halt(department, reason)
                return self._block(department, action, "ad_credit_cap_exceeded", reason, halted=True)
            if projected_day > ad_daily_cap:
                reason = (
                    f"ad credits {projected_day:g} would exceed the {ad_daily_cap:g}/day pacing cap "
                    f"({totals['daily_ad_credits']:g} already spent today)"
                )
                self.halt(department, reason)
                return self._block(department, action, "ad_pacing_exceeded", reason, halted=True)

        parts = [f"{department}/{action} allowed"]
        if action in self.gated_actions and not self.requires_approval(action):
            parts.append("autopilot, no approval")
        if usd:
            parts.append(f"${usd:.4f} api")
        if ad_credits:
            parts.append(f"{ad_credits:g} ad credits")
        summary = ", ".join(parts)
        event = journal.log_event(
            "shield_allow",
            summary,
            actor=actor,
            department=department,
            payload={
                "action": action,
                "approval_id": approval_id,
                "mode": self.mode,
                "note": note or None,
            },
            db_path=self.db_path,
            md_path=self.md_path,
        )
        if usd:
            journal.record_spend(
                department, "api_usd", usd, note or action, event_id=event["id"], db_path=self.db_path
            )
        if ad_credits:
            journal.record_spend(
                department,
                "ad_credits",
                ad_credits,
                note or action,
                event_id=event["id"],
                db_path=self.db_path,
            )
        return Decision(True, "allowed", summary, department, action)
