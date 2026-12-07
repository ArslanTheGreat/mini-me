#!/usr/bin/env python3
"""Lead CLI — the operator entry point for the Lead Agent OS.

Examples
--------
    python3 scripts/lead.py init
    python3 scripts/lead.py status
    python3 scripts/lead.py request --department roblox --action ad_spend \
        --summary "200 ad credits for Title A, 20/day over 10 days"
    python3 scripts/lead.py approve 1 --operator you --token <token>
    python3 scripts/lead.py gate --department roblox --action ad_spend \
        --ad-credits 20 --approval 1 --token <token>
    python3 scripts/lead.py check-playbooks

Exit codes: 0 allowed/ok, 3 blocked, 2 configuration or usage error, 1 failed check.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from lib import env, journal, shield as shield_lib  # noqa: E402

EXIT_OK = 0
EXIT_BLOCKED = 3
EXIT_CONFIG = 2
EXIT_FAILED = 1

REQUIRED_SECTIONS = (
    "## Goal",
    "## Execution Steps",
    "## Hard Rules",
    "## Toolbox Links",
    "## Done Means",
)


def make_shield(args: argparse.Namespace) -> shield_lib.Shield:
    db = Path(args.db).expanduser().resolve() if args.db else None
    md = Path(args.md).expanduser().resolve() if args.md else None
    halt = Path(args.halt_dir).expanduser().resolve() if args.halt_dir else None
    return shield_lib.Shield(
        args.rules, db_path=db, md_path=md, halt_dir=halt
    )


# --------------------------------------------------------------------- commands
def cmd_init(args: argparse.Namespace) -> int:
    report = journal.init(args.db, args.md)
    print(json.dumps(report, indent=2))
    check = journal.verify_chain(args.db)
    print(f"chain: {'ok' if check['ok'] else 'BROKEN at event ' + str(check['broken_at'])} "
          f"({check['events']} events)")
    return EXIT_OK if check["ok"] else EXIT_FAILED


def cmd_status(args: argparse.Namespace) -> int:
    sh = make_shield(args)
    journal.init(args.db, args.md)
    print(f"rules: {sh.rules_path}")
    print(f"mode:  {sh.mode}")
    if sh.autopilot:
        print("       gated actions (publish/upload/deploy/spend) run without a token")
    print("")
    print(f"{'department':<14} {'api $/mo':>16} {'ad credits (mo)':>18} {'ad credits (day)':>20}  state")
    for name in sh.departments():
        s = sh.spend_summary(name)
        state = "HALTED" if s["halted"] else ("simulation" if s["simulation_only"] else "active")
        api = f"{s['monthly_api_usd']:.2f}/{s['monthly_api_usd_cap']:.2f}"
        ad_m = f"{s['monthly_ad_credits']:g}/{s['monthly_ad_credit_cap']:g}"
        ad_d = f"{s['daily_ad_credits']:g}/{s['daily_ad_credit_cap']:g}"
        print(f"{name:<14} {api:>16} {ad_m:>18} {ad_d:>20}  {state}")

    pending = journal.list_approvals(db_path=args.db)
    print("")
    if pending:
        print("open approvals:")
        for row in pending:
            print(
                f"  #{row['id']:<3} {row['status']:<8} {row['department']}/{row['action']}"
                f"  {row['summary']}"
            )
    else:
        print("open approvals: none")

    events = journal.tail(5, args.db)
    print("")
    print("recent events:")
    for row in events:
        dept = row["department"] or "-"
        print(f"  #{row['id']:<4} {row['ts']} {dept:<12} {row['kind']:<18} {row['summary']}")

    chain = journal.verify_chain(args.db)
    print("")
    print(f"chain: {'ok' if chain['ok'] else 'BROKEN at event ' + str(chain['broken_at'])}")
    return EXIT_OK if chain["ok"] else EXIT_FAILED


def cmd_log(args: argparse.Namespace) -> int:
    event = journal.log_event(
        args.kind,
        args.summary,
        actor=args.actor,
        department=args.department,
        db_path=args.db,
        md_path=args.md,
    )
    print(f"logged event #{event['id']} ({event['hash'][:12]})")
    return EXIT_OK


def cmd_request(args: argparse.Namespace) -> int:
    approval = journal.request_approval(
        args.department,
        args.action,
        args.summary,
        requested_by=args.actor,
        db_path=args.db,
        md_path=args.md,
    )
    print(f"approval #{approval['id']} requested: {approval['department']}/{approval['action']}")
    print(f"summary: {approval['summary']}")
    print(f"token:   {approval['token']}   <-- show this to the operator only")
    print(f"next:    python3 scripts/lead.py approve {approval['id']} --operator <you> "
          f"--token {approval['token']}")
    return EXIT_OK


def cmd_decide(args: argparse.Namespace, decision: str) -> int:
    try:
        row = journal.decide_approval(
            args.id, decision, args.operator, args.token, db_path=args.db, md_path=args.md
        )
    except journal.ApprovalError as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return EXIT_CONFIG
    print(f"approval #{row['id']} {row['status']} by {row['decided_by']}: {row['summary']}")
    return EXIT_OK


def cmd_approve(args: argparse.Namespace) -> int:
    return cmd_decide(args, "approved")


def cmd_reject(args: argparse.Namespace) -> int:
    return cmd_decide(args, "rejected")


def cmd_gate(args: argparse.Namespace) -> int:
    sh = make_shield(args)
    try:
        decision = sh.evaluate(
            args.department,
            args.action,
            usd=args.usd,
            ad_credits=args.ad_credits,
            approval_id=args.approval,
            token=args.token,
            note=args.note,
            actor=args.actor,
        )
    except shield_lib.ShieldConfigError as exc:
        print(f"config error: {exc}", file=sys.stderr)
        return EXIT_CONFIG

    print(json.dumps(decision.as_dict(), indent=2))
    if decision.allowed:
        return EXIT_OK
    print(f"BLOCKED [{decision.code}]: {decision.reason}", file=sys.stderr)
    return EXIT_BLOCKED


def cmd_resume(args: argparse.Namespace) -> int:
    sh = make_shield(args)
    try:
        sh.department_rules(args.department)
    except shield_lib.ShieldConfigError as exc:
        print(f"config error: {exc}", file=sys.stderr)
        return EXIT_CONFIG
    existed = sh.resume(args.department, operator=args.operator)
    print(
        f"{args.department}: {'resumed' if existed else 'was not halted'}"
    )
    return EXIT_OK


def cmd_check_playbooks(args: argparse.Namespace) -> int:
    playbook_dir = ROOT / "playbooks"
    files = sorted(playbook_dir.glob("*.md"))
    if not files:
        print(f"no playbooks found in {playbook_dir}", file=sys.stderr)
        return EXIT_FAILED
    failures = 0
    for path in files:
        text = path.read_text(encoding="utf-8")
        missing = [section for section in REQUIRED_SECTIONS if section not in text]
        if missing:
            failures += 1
            print(f"FAIL {path.name}: missing {', '.join(missing)}")
        else:
            print(f"ok   {path.name}: five sections present")
    if failures:
        print(f"{failures} playbook(s) incomplete", file=sys.stderr)
        return EXIT_FAILED
    print(f"{len(files)} playbooks valid")
    return EXIT_OK


# ----------------------------------------------------------------------- parser
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lead", description="Lead Agent OS operator CLI (safety gates + journal)"
    )
    parser.add_argument("--db", help="override ledger database path")
    parser.add_argument("--md", help="override Markdown mirror path")
    parser.add_argument("--rules", help="override shield rules path")
    parser.add_argument("--halt-dir", help="override halt-marker directory")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="create/migrate the ledger").set_defaults(func=cmd_init)
    sub.add_parser("status", help="caps, spend, halts, approvals").set_defaults(func=cmd_status)

    log = sub.add_parser("log", help="append a journal event")
    log.add_argument("--kind", required=True)
    log.add_argument("--summary", required=True)
    log.add_argument("--department")
    log.add_argument("--actor", default="lead")
    log.set_defaults(func=cmd_log)

    request = sub.add_parser("request", help="request operator approval for a gated action")
    request.add_argument("--department", required=True)
    request.add_argument("--action", required=True)
    request.add_argument("--summary", required=True)
    request.add_argument("--actor", default="lead")
    request.set_defaults(func=cmd_request)

    approve = sub.add_parser("approve", help="approve a pending request")
    approve.add_argument("id", type=int)
    approve.add_argument("--operator", required=True)
    approve.add_argument("--token", required=True)
    approve.set_defaults(func=cmd_approve)

    reject = sub.add_parser("reject", help="reject a pending request")
    reject.add_argument("id", type=int)
    reject.add_argument("--operator", required=True)
    reject.add_argument("--token", required=True)
    reject.set_defaults(func=cmd_reject)

    gate = sub.add_parser("gate", help="evaluate an action through Shield")
    gate.add_argument("--department", required=True)
    gate.add_argument("--action", required=True)
    gate.add_argument("--usd", type=float, default=0.0)
    gate.add_argument("--ad-credits", type=float, default=0.0)
    gate.add_argument("--approval", type=int)
    gate.add_argument("--token")
    gate.add_argument("--note", default="")
    gate.add_argument("--actor", default="lead")
    gate.set_defaults(func=cmd_gate)

    resume = sub.add_parser("resume", help="clear a department halt")
    resume.add_argument("--department", required=True)
    resume.add_argument("--operator", default="operator")
    resume.set_defaults(func=cmd_resume)

    sub.add_parser("check-playbooks", help="validate the five mandatory sections").set_defaults(
        func=cmd_check_playbooks
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.func(args))
    except shield_lib.ShieldConfigError as exc:
        print(f"config error: {exc}", file=sys.stderr)
        return EXIT_CONFIG


if __name__ == "__main__":
    env.load()
    raise SystemExit(main())
