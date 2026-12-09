"""Write the one-line Friday 5 PM hotfix commit message."""

from pathlib import Path

LINE = "fix: kill the retry loop eating prod at 5pm Friday; freeze till Monday"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
