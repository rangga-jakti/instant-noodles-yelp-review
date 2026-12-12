"""Entry for the instant noodles' one-line Yelp review bounty.

The noodles review living with their owner, Yelp style: a star rating
up front, then the complaint, all inside 199 characters on one line.
"""

REVIEW = (
    "★★☆☆☆ Management punched my brick through the wrapper, ate the "
    "dry crumbs over the sink, then called it dinner. "
    "Health code violation."
)

MAX_CHARS = 199
STARS = "★☆"


def validate(review: str) -> None:
    assert len(review) <= MAX_CHARS, (
        f"{len(review)} characters, the cap is {MAX_CHARS}"
    )
    assert "\n" not in review, "a one-line review stays on one line"
    rating = review.split(" ", 1)[0]
    assert len(rating) == 5 and all(ch in STARS for ch in rating), (
        "the review must open with a five-star rating"
    )
    assert "☆★" not in rating, "filled stars come before the empty ones"
    assert review.endswith("."), "even an angry review ends properly"


def main() -> None:
    validate(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
