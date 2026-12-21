import os

ENTRY = "Your mother hid my car keys, so I hid hers. We are both grounded now. She is negotiating through the kitchen door. - Grandpa"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # read-back guard: judge reads this exact file, one line within cap
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200


if __name__ == "__main__":
    main()
