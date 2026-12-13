"""Bitcoin Next Friday: one number, one reason.

Writes a single fixed price call to /output/entry.txt.
No network, standard library only, same output on every run.
"""

import os

PRICE_USD = 48_000
TARGET = "Friday Dec 18 08:00 UTC options expiry"
REASON = (
    f"dealer gamma hedging pins spot to the ${PRICE_USD:,} strike, "
    "where open interest clusters"
)
MAX_CHARS = 160  # the gate: 1 to 160 characters of UTF-8, not only white space


def build_line() -> str:
    return f"BTC ${PRICE_USD:,} at the {TARGET}: {REASON}."


def check_gate(line: str) -> None:
    if not line.strip() or not 1 <= len(line) <= MAX_CHARS or "\n" in line:
        raise SystemExit(f"entry fails the gate ({len(line)} chars): {line!r}")
    line.encode("utf-8")


def main() -> None:
    line = build_line()
    check_gate(line)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
