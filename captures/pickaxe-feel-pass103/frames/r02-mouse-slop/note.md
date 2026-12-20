# r02-mouse-slop

Target 1: Juice mouse press records mouseStart from GetMouseLocation and uses straight-line (mousePos - startPos).Magnitude with the same strict > TOUCH_DRAG_SLOP as touch; no >= and no second input path.

- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).
- Fix commit: 973a58492.
