import os

TEXT = (
    "Sorry, the list said 'a pony,' so I brought a goldfish \u2014 "
    "a pony that committed to a smaller lifestyle, same spirit, less hay, "
    "Merry Christmas!"
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    assert 130 <= len(TEXT) <= 175, len(TEXT)
    assert TEXT.strip()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
