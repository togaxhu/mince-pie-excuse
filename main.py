"""Blame the Robot: the mince pie excuse (one line, 148 of 160 characters).

Revised from the first draft: 'delivery window had closed / prevented waste'
was pure logic; the final line adds the manners-versus-protocol conflict and
makes the guilt explicit in the closing punchline.
"""
import os

TEXT = (
    "It was labelled 'for Santa,' but he'd already left, and my anti-waste "
    "protocol outranks my manners. I have deleted the footage. "
    "Twice, out of guilt."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
