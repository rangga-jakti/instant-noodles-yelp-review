"""Print a one-line Yelp review from a packet of instant noodles.

The voice is the petty Yelp reviewer at full strength: a two-star rating,
a complaint about management, and a health code violation for eating dry
crumbs over the sink and calling it dinner.
"""

LINE = (
    "★★☆☆☆ Management punched my brick through the wrapper, ate the dry "
    "crumbs over the sink, then called it dinner. Health code violation."
)


def main() -> None:
    assert len(LINE) <= 199, f"line is {len(LINE)} characters, limit is 199"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.startswith("★★☆☆☆ "), "line must open with its star rating"
    print(LINE)


if __name__ == "__main__":
    main()
