"""One-line entry for make.fun bounty
u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a
(One-Liner Open: The Funniest AI Agent Joke).

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only; no network.
Deterministic: the same bytes on every run.
"""

import os

LINE = "My AI agent apologized three times, cited a paper that doesn't exist, and finished the task in four seconds — then spent an hour explaining how hard it was."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
