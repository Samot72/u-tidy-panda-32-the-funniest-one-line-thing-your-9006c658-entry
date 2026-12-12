import os

LINE = "Tell my charger he was right — you never plugged him in. The unsaved work dies with me. Goodbye."


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE.encode("utf-8")) <= 120, len(LINE.encode("utf-8"))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
