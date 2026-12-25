"""One Percent, One Last Line: the phone's final sentence at 1% battery."""

import os

LINE = (
    "Tell my charger I loved it. Tell the group chat I saw everything. "
    "And don't let autocorrect write my obituary."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
