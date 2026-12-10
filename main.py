from pathlib import Path

LINE = (
    "Session expired: for your security, we've forgotten you, your cart, "
    "and the form you just spent 20 minutes perfecting—please log in again."
)


def main() -> None:
    """Write the one-line session-expired notice for grading."""
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
