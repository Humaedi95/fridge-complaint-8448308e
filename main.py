"""Write one deterministic fridge complaint to the output file."""

import os
from pathlib import Path

# Tightened after a first draft: same small, specific grievance, but the
# semicolon lands the punchline faster and the shorter text helps ties.
LINE = (
    "You put the empty milk carton back in me like I'll refill it out of "
    "pity; I keep food cold, I don't do miracles."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
