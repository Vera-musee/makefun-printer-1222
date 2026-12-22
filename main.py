import os

# Statement issued by the printer, in three breaths.
STATEMENT = (
    "I didn't jam.",
    "I saw your deadline, panicked on your behalf,",
    "and held the page hostage until we both calmed down.",
)


def print_statement():
    text = " ".join(STATEMENT)
    where = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(where, exist_ok=True)
    with open(os.path.join(where, "entry.txt"), "w", encoding="utf-8") as tray:
        tray.write(text + "\n")


if __name__ == "__main__":
    print_statement()
