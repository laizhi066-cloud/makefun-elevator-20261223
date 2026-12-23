# The elevator explains why it stopped between floors.
# Fourteen licked buttons later, it has earned the pause.
import os

LINE = "I stopped at 6.5 because your toddler licked all 14 buttons, hit the alarm twice, and you filmed it like a nature documentary."
LIMIT = 160

def main() -> None:
    if "\n" in LINE:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"entry length {len(LINE)} outside 1..{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
