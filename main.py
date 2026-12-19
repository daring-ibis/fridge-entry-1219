from pathlib import Path

ENTRY = "Midnight: I opened the fridge, the ice maker slow-clapped, and I took a bow—I'd opened it four times and nothing had changed."


def validate_entry(entry: str) -> None:
    if not entry.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line with no newline characters.")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"Entry must be between 1 and 280 characters; got {len(entry)}.")


def write_entry() -> None:
    validate_entry(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
