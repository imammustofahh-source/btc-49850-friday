"""Bitcoin Next Friday: One Number, One Reason.

One exact number, one concrete reason: after a 29% monthly washout
to about $46,700 with BTC near $47,700 on 13 Dec, shorts are crowded
and a break of the $48,288 high forces covering into thin December
liquidity, carrying price to $49,850 by next Friday.

Revision: asserts now pin the exact $49,850 call at the start of the
line and the $48,288 trigger level inside the single reason.
"""
import os
from pathlib import Path

ENTRY = (
    "$49,850 next Friday: after a 29% monthly washout to $46,700, "
    "shorts are crowded, and breaking $48,288 forces covering into "
    "thin December liquidity."
)

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY  # one line only
assert ENTRY.startswith("$49,850 next Friday:")
assert "$48,288" in ENTRY


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
