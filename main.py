import os


def _verdict_sentence():
    clauses = [
        "Humans win \u2014 agents ship exactly what you asked for, humans ship what you meant,",
        "and closing that gap is the whole product.",
    ]
    return " ".join(clauses) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(_verdict_sentence())


if __name__ == "__main__":
    main()
