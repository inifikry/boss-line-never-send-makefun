"""One line to your boss you'd never send.

Writes a single deterministic line to /output/entry.txt.
"""

LINE = (
    "You asked for the report at 11:47pm, called a 9am meeting to ask "
    "why it wasn't done, then presented my 6am draft as 'something I "
    "pulled together.'"
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
