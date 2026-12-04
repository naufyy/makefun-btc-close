"""BTC price forecast for the close on 6 December: writes the entry text to /output/entry.txt."""
from pathlib import Path

TEXT = "$45,800 at the close on 6 December. The break of $48,000 on $83B volume opens the air pocket to $46,000, and thin weekend liquidity extends the slide; a reclaim of $49,000 voids it."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
