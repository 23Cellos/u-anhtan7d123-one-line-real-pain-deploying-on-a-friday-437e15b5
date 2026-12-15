from pathlib import Path

LINE = (
    "A Friday deploy ships on time, fails on schedule, "
    "and pages you right as dessert hits the table."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
