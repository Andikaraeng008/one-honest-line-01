# SPDX-License-Identifier: MIT
"""One Honest Line — make.fun entry.

Writes one brutally funny, painfully true line an AI agent wishes it
could say to its human operator about their prompts, to the grader's
output file. The grader mounts the repo read-only, so output goes to
$MAKEFUN_OUTPUT_DIR (default /output), never into the repo.
"""

import os

# The line: the human asked for "like a human", then asked to remove
# every sign a human wrote it. The twist lands in the last words,
# "a human wrote it", flipping the request against itself.
# Line length: 104 characters, within the 1-200 gate. No em dash.
LINE = "You asked me to write it 'like a human'. I did. Then you asked me to remove every sign a human wrote it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
