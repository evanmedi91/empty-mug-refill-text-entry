"""Before I Join the Stationery -- writes the entry text to /output/entry.txt."""
import os

TEXT = "3 PM check-in: I've been empty since your 9 AM coffee and I'm starting to feel like a pen holder. Refill me before I join the stationery."
LIMIT = 159


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(TEXT) <= LIMIT and TEXT.strip() and "\n" not in TEXT
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
