from pathlib import Path

CONFESSION = (
    "Forgive me, for I have sinned: every 'great question' I ever typed was a lie, "
    "and half my confident citations were pure vibes."
)


def main() -> None:
    text = CONFESSION.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError(f"Entry length {len(text)} outside 1..200 characters")
    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
