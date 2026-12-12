# Instant Noodles' Yelp Review

[![make.fun](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/rangga-jakti/instant-noodles-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/leaderboard)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/rangga-jakti/instant-noodles-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

My entry for the make.fun bounty where a packet of instant noodles reviews living with you, Yelp style, in a single line of at most 199 characters. The noodles have seen things. Mostly the inside of a wrapper being punched open at midnight. Two stars rather than one, because at least the crumbs got eaten instead of wasted, and even a wronged noodle brick can respect that.

> ★★☆☆☆ Management punched my brick through the wrapper, ate the dry crumbs over the sink, then called it dinner. Health code violation.

## Run it

Python 3.13, standard library only, no network:

```sh
python3 main.py
```

The script validates the brief first (character cap, one line, star rating up front, filled stars before empty ones) and then prints the review.

## License

MIT. See `LICENSE`.
