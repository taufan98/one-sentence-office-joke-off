"""The One-Sentence Office Joke-Off — builder A entry.

Writes one original office-life joke (inbox / reply-all angle) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). No network, no dependencies.
"""

import os

JOKE = "I hit reply-all to say 'please stop replying all,' and thirty-seven coworkers replied all to agree with me."


def validate(joke: str) -> str:
    """Validate the joke: non-empty, a single line, 1-199 characters."""
    if not joke or not joke.strip():
        raise ValueError("joke must not be empty or only whitespace")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be exactly one line")
    if len(joke) > 199:
        raise ValueError(f"joke is {len(joke)} characters, over the 199 limit")
    return joke


def main() -> None:
    joke = validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(joke)
    print(f"Wrote {len(joke)} characters to {out_path}")


if __name__ == "__main__":
    main()
