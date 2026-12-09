from pathlib import Path

LINE = (
    "My fourteen-pound, notched-ear orange tabby hauls the damp dish sponge "
    "upstairs at 4:12 a.m., drops it on my pillow, and yowls like he caught "
    "a rabbit until I tell him he's a good hunter."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
