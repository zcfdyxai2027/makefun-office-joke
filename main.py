"""
Deterministic offline entry for make.fun bounty:
One-Line Office Joke Laugh-Off.
Prints a single-line original English office joke (<= 200 chars) to stdout.
Zero external dependencies, zero network access.
"""

JOKE = "I don't have a job, I have a recurring calendar invite that occasionally pays me."


def main() -> int:
    print(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
