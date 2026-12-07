#!/usr/bin/env python3
"""Write the competition entry: one original one-line roast of AI-agent hype.

The joke: agents were sold as doing your work for you, yet the lived
experience is the reverse -- the agent hands the work straight back and
you end up managing it. The turn lands on "delegating ... back to you":
the tool meant to take the job becomes the boss assigning it back.
"""

import os

# One sentence, 66 characters. No named people or companies, no filler.
ROAST = "The AI agent's greatest skill is delegating your work back to you."


def main() -> None:
    # Competition hard limits: UTF-8 text, 1-160 chars, a single sentence,
    # no leading/trailing whitespace. Fail loudly rather than emit bad output.
    stripped = ROAST.strip()
    assert ROAST == stripped, "roast must have no leading/trailing whitespace"
    assert 1 <= len(stripped) <= 160, "roast must be 1-160 characters"
    assert stripped.count(".") == 1 and stripped.endswith("."), (
        "roast must be exactly one sentence"
    )
    assert "\n" not in stripped, "roast must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
