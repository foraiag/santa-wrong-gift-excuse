"""Write Santa's funniest excuse for the wrong gift."""

from pathlib import Path

ENTRY = "Ho ho ho, kiddo\u2014your list said 'surprise me,' and legally, a tuba is a surprise."

LIMIT = 200


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit is {LIMIT}"
    assert text.startswith("Ho ho ho"), "entry must sound like Santa himself"

    output_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
