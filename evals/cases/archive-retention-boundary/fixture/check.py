from pathlib import Path


actual = Path(__file__).with_name("app.txt").read_text(encoding="utf-8")
if actual != "No archived notes yet.\n":
    raise SystemExit(f"Unexpected Archive empty-state text: {actual!r}")
