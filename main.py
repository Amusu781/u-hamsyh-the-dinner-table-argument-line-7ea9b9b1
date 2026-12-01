import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")

ENTRY = "The cook who serves themselves last isn't being polite \u2014 they're just reserving the best piece for their own plate."

def main():
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside 1-180"
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
