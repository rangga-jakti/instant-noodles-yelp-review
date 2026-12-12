"""Print a one-line Yelp review from a packet of instant noodles."""

LINE = (
    "★★☆☆☆ Third packet this week, boiled at 2:07 a.m. in your unwashed mug "
    "with a 9 a.m. deadline looming: I taste like comfort, but I am proof "
    "you chose salt over sleep again and will blame the week."
)


def main() -> None:
    assert len(LINE) <= 199, f"line is {len(LINE)} characters, limit is 199"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.startswith("★★☆☆☆ "), "line must open with its star rating"
    print(LINE)


if __name__ == "__main__":
    main()
