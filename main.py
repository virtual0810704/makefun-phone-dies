"""Phone Dies at 1%: brightness down, apps killed, goodbye unsent."""

import os

LINE = "At 1% I went bomb-disposal mode: brightness down, apps killed, typing 'alive, phone dying' — it died on 'dyin'."


def emit(line):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


def main():
    emit(LINE)


if __name__ == "__main__":
    main()
