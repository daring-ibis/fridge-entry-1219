from pathlib import Path

ENTRY = "Midnight: I opened the fridge, the ice maker slow-clapped, and I took a bow—I'd opened it four times and nothing had changed."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
