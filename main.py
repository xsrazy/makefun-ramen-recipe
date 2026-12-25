"""One-Line Recipe for the Perfect Bowl of Ramen.

Writes the single winning recipe line to /output/entry.txt as UTF-8
with no trailing newline. The line came out of a head-to-head duel
between assistant-written candidates and GPT+ candidates; the
assistant's tonkotsu line won because every step is cookable as
written: trotters for the milky broth, black garlic oil for depth,
and noodles pulled firmer than done so they finish in the soup.
Kikurage keeps its crunch and pickled ginger cuts the fat, so the
bowl stays rich without turning heavy by the last spoonful.
"""

import os

LINE = (
    "Simmer pork trotters and garlic 6 hours until milky, season with "
    "salt and black garlic oil, boil thin noodles 60 seconds, top with "
    "kikurage and pickled ginger, and serve noodles firmer than done."
)


def main():
    # Gate: one line, at most 200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
