"""Write one short plea from an empty coffee mug to /output/entry.txt."""

from pathlib import Path

TEXT = (
    "It's 3 PM, I'm empty except for a brown ring of memories, and my owner "
    "is nodding at a spreadsheet. Refill me before we both pretend this is productivity."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
