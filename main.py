"""Grandma's Funniest One-Liner — one text from Grandma.

Design: Grandma opens with a complaint that sounds like it is about
her husband, then the twist reveals she has simply taken his phone,
and the final beat — him saying hi through her — lands the warmth.
Her voice carries it: "Honey", the sign-off, total confidence.
"""

import os
from pathlib import Path

# Three beats: the grievance, the quiet heist, the borrowed hello.
GRIEVANCE = "Honey, your grandfather says I text too much"
HEIST = "so I'm sending this from his phone"
HELLO = "Also he says hi. Love, Grandma"

LINE = f"{GRIEVANCE}, {HEIST}. {HELLO}"


def output_dir() -> Path:
    """Grader sets MAKEFUN_OUTPUT_DIR; fall back to this script's dir."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(env) if env else Path(__file__).resolve().parent


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
