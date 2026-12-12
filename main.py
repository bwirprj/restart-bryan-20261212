import os

LINE = "Restart required to install updates. Your 40 unsaved tabs, 3 half-typed emails and this exact moment were not consulted."


def main():
    text = LINE.strip()
    if len(text) == 0 or len(text) > 199:
        raise ValueError("restart line length is out of range")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
