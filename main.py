from pathlib import Path

LINE = (
    "Friday deploy: I rented my weekend to prod, and Saturday "
    "at 3 a.m. the rent is paid in pager alarms."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
