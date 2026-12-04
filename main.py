"""Bitcoin price call for 14:00 UTC 5 December 2026.

Writes a single 280-character forecast to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; writes nothing into the repository at runtime.
"""

import os

ENTRY = (
    "BTC/USD $54,200 at 14:00 UTC 5 Dec 2026. Thursday's quantum-fear "
    "crash ran $59,500 to a $50,855 low; with $2.6B of longs flushed, "
    "shorts are covering and the bounce stalls below broken $55,000 "
    "resistance, settling near $54,200. A fresh break under $50,800 "
    "voids this call."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
