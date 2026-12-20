"""Toddler's one-line negotiation.

Draft thinking: a toddler negotiates like a tiny union lawyer:
one tiny concession, absurd conditions, then declaring it final.
The pea is the concession, broccoli apologising is the absurd
condition, and the cookie as witness makes it feel contractual.
"Also juice" after "final offer" is the classic toddler add-on.
"""

import os

# Final: "Also juice" after final offer, sealed with "No take-backs."
LINE = (
    "I'll eat ONE pea if broccoli says sorry and the cookie gets "
    "to watch. Final offer. Also juice. No take-backs."
)

MAX_CHARS = 120


def main() -> None:
    # Normalize whitespace so the negotiation is one firm line.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
