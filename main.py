"""Bitcoin Next Friday: One Number, One Reason.

One concrete scene, specific numbers, turn in the last clause,
per the winner patterns in the make.fun playbook.
"""
import os
from pathlib import Path

ENTRY = '$49,850 next Friday: after a 29% monthly washout to $46,700, shorts are crowded, and breaking $48,288 forces covering into thin December liquidity.'

assert 1 <= len(ENTRY) <= 160, len(ENTRY)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
