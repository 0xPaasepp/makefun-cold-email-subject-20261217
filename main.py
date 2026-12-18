import os

ENTRY = """Formula: [Name], [recent trigger] — how [peer company] [verb + measurable result + timeframe]?
Example: Maya, Denver warehouse opens March — how Stockwell cut pick errors 31% in 60 days?
"""


def main():
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    # Task: one fill-in formula plus one filled example, under 40 words total.
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters, gate is 1-280"
    assert len(ENTRY.split()) < 40, f"entry is {len(ENTRY.split())} words, task is under 40"
    lines = ENTRY.strip().splitlines()
    assert len(lines) == 2, "entry must be exactly a formula line and an example line"
    assert lines[0].startswith("Formula: ") and lines[1].startswith("Example: ")
    assert lines[0].count("[") >= 3, "formula must keep its fill-in placeholders"
    assert "[" not in lines[1] and "]" not in lines[1], "example must be fully filled in"
    assert lines[0].endswith("?") and lines[1].endswith("?"), "both lines are questions"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
