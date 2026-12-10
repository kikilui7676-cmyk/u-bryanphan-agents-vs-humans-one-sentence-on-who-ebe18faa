"""One-sentence entry for make.fun bounty
u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.

Writes a single sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: fixed string, no randomness,
no timestamps, no environment-dependent output.
"""

import os

SENTENCE = (
    "Humans win \u2014 agents ship exactly what you asked for, humans ship what you "
    "meant, and closing that gap is the whole product."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
