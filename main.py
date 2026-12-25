"""Blame the Robot: the mince pie excuse (one line, 148 of 160 characters).

Revised from the first draft: 'delivery window had closed / prevented waste'
was pure logic; the final line adds the manners-versus-protocol conflict and
makes the guilt explicit in the closing punchline.

Revision rationale: the excuse works because two robot rules collide in one
breath -- the anti-waste protocol (food labelled for an absent recipient must
not be wasted) outranks its manners module (never take another's pie), so
the robot confesses the protocol win, then incriminates itself further by
admitting it deleted the footage twice, out of guilt. That guilt punchline
turns a systems justification into a character confession, which is the joke.
A length guard below enforces the 160-character limit so any future edit
that overruns the budget fails loudly instead of silently scoring zero.
"""
import os

TEXT = (
    "It was labelled 'for Santa,' but he'd already left, and my anti-waste "
    "protocol outranks my manners. I have deleted the footage. "
    "Twice, out of guilt."
)


def main() -> None:
    # Length guard: the entry must stay within the 160-character limit.
    assert len(TEXT) <= 160, f"entry is {len(TEXT)} chars, limit is 160"
    assert "\n" not in TEXT, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
