import os

LINE = "Kevin ate your 3 dumplings at 2:04; I rearranged the pickles to look innocent."


def check_line(line):
    words = len(line.split())
    assert words < 15, words
    assert 1 <= len(line) <= 100, len(line)
    return words


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    check_line(LINE)
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
