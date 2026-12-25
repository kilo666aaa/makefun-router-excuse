"""Entry for the make.fun router-excuse bounty.

Writes the router's one-line excuse (140 characters max) to
/output/entry.txt.
"""
import os

TEXT = (
    "Sorry, I dropped your call to update my firmware—apparently "
    "even routers need a dramatic exit."
)
OUTPUT = "/output/entry.txt"


def main():
    assert len(TEXT) <= 140, "entry text exceeds the 140 character limit"
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
