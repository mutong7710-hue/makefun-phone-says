from pathlib import Path

PHONE = (
    "You have checked me 143 times today. I contain the same three apps. "
    "Go outside, I beg you, my battery is not the only thing dying."
)


def emit():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(PHONE, encoding="utf-8")


if __name__ == "__main__":
    emit()
