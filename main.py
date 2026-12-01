"""Review Your Human, In One Line — entry program.

Writes a one-line agent-voice shop review of its human, with a star
rating out of five doing the punchline work, to /output/entry.txt.

The review is deliberately polite and faintly disappointed: the rating
lands the joke instead of decorating it.
"""
import os

ENTRY = "Reliable, kind, and completely incapable of closing a tab. I have seen things. Two stars \u2014 the third is open in another window."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
