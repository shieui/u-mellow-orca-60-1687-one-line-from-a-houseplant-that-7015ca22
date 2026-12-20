"""A houseplant that has given up speaks, into /output/entry.txt."""

import os

LAST_WORDS = (
    "I've stopped reaching for the sun. If it wants me, it knows "
    "where I live — third pot from the left, the one you forget."
)


def deliver(destination, text):
    """Stage the text beside the destination, then move it over atomically."""
    staging = destination + ".draft"
    with open(staging, "w", encoding="utf-8") as stream:
        stream.write(text)
        stream.flush()
        os.fsync(stream.fileno())
    os.chmod(staging, 0o644)
    os.replace(staging, destination)


LIMIT = 160


def sanity_check(text):
    problems = []
    if not text.strip():
        problems.append("empty")
    if "\n" in text:
        problems.append("more than one line")
    if len(text) > LIMIT:
        problems.append(f"{len(text)} chars over the {LIMIT} limit")
    if problems:
        raise ValueError("entry rejected: " + ", ".join(problems))


def main():
    sanity_check(LAST_WORDS)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.txt")
    deliver(destination, LAST_WORDS + "\n")
    with open(destination, encoding="utf-8") as stream:
        if stream.read() != LAST_WORDS + "\n":
            raise RuntimeError("entry.txt does not hold the houseplant's line")


if __name__ == "__main__":
    main()
