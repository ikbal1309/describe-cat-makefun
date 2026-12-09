from pathlib import Path

LINE = (
    "My fifteen-pound, snaggletoothed calico stole my ergonomic chair in 2023, "
    "hisses if I touch the armrest, and uses the $80 cat bed I bought to bribe "
    "her strictly as a step stool to climb back up."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
