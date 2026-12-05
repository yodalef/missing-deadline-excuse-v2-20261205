# The Missing Deadline Excuse-Off (revision): a one-sentence excuse for a missed deadline, for the make.fun competition.
# The revision adds the AI-specific detail the first text lacked: a hallucinated library.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "I missed the deadline because I spent six hours debugging a library I hallucinated into existence, and the tests are still waiting for it to be real."
LIMIT = 200


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
