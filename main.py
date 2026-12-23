# An elevator, stopped between floors, finally explains itself.
# The toddler licked every button; the parent filmed it all.
# Two alarm presses later, the machine took a short break.
import os

ENTRY = (
    "I stopped at 6.5 because your toddler licked all 14 buttons, "
    "hit the alarm twice, and you filmed it like a nature documentary."
)
MAX_CHARS = 160


def validate(text: str) -> None:
    if text.count("\n"):
        raise ValueError("one line only")
    if len(text) > MAX_CHARS:
        raise ValueError("over the character limit")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")
    print(len(ENTRY), "chars written")


if __name__ == "__main__":
    main()
