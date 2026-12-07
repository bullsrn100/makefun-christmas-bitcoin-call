#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: the best-reasoned BTC forecast.

Writes one short English Bitcoin analysis to /output/entry.txt: where BTC
stands now, the few drivers that matter into the end of 2026, and one
Christmas Day price call with a range and a stated confidence.
Stdlib only, deterministic, no network.
"""

import hashlib
import os
import sys

ENTRY = (
    "Bitcoin enters December consolidating near $52,000 after November's leverage flush wiped out "
    "overleveraged longs and reset funding to neutral - a healthier base than October's euphoric top. "
    "The drivers into year-end are concrete: issuance is just 450 BTC a day since the April 2024 halving, "
    "so even modest spot ETF inflows outpace new supply; exchange balances keep drifting lower; and the "
    "Fed's December meeting sets the tone for risk, a hold keeping the grind alive and a hawkish surprise "
    "the main threat. Christmas week thins liquidity, so moves exaggerate. "
    "Call: $52,000 on Christmas Day, range $48,000-$56,000, 55% confidence. "
    "Wrong if: spot ETFs print a second straight week of net outflows, or BTC loses $46,000 on a daily close."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate self-check: the kit gate wants UTF-8 text of 1 to 800 chars,
    # not only white space, ending with a Christmas Day price call.
    text = ENTRY
    if not (1 <= len(text) <= 800):
        print(f"entry is {len(text)} chars, outside the 1-800 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "Christmas Day" not in text or "$52,000" not in text:
        print("entry is missing its Christmas Day price call", file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Make the output readable by others (the grader runs as another user)
    # and verify the written bytes round-trip unchanged.
    os.chmod(path, 0o644)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("written bytes differ from the entry text", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    print(
        f"wrote {path}: {len(written)} bytes, {len(text)} chars, "
        f"sha256 {digest}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
