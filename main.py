"""Write the houseplant performance-review entry to /output/entry.txt."""

import os

ENTRY = (
    "Overall: 2 out of 5. Watered by guilt, rotated twice a year. "
    "The landlord's ad calls me 'low maintenance' — the new tenant "
    "already killed my predecessor."
)
GATE = 180
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text, gate):
    """Reject entries that break the contest gate or span lines."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > gate:
        raise ValueError(f"entry is {len(text)} chars, gate is {gate}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    validate_entry(ENTRY, GATE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {OUTPUT_PATH}: {len(ENTRY)} chars (gate {GATE})")


if __name__ == "__main__":
    main()
