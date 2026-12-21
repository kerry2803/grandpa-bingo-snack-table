import os

ENTRY = (
    "Your mother hid my car keys, so I hid hers. "
    "We are both grounded now. "
    "She is negotiating through the kitchen door. - Grandpa"
)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return target


def verify(path):
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    assert content == ENTRY
    assert "\n" not in content
    assert 1 <= len(content) <= 200
    assert content.endswith("- Grandpa")


if __name__ == "__main__":
    verify(write_entry())
