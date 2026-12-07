#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt (or $OUTPUT_DIR/entry.txt)."""
import hashlib
import os

LINE = 'I would buy $100 of instant noodles and a lottery ticket, because the noodles keep me alive and the ticket keeps me dreaming.'
EXPECTED_LEN = 125
EXPECTED_SHA256 = "36c8955db1aa17e7123c520e0b6fd61f630d6914fb6a5fa7c3749226034b1c1b"

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    assert len(LINE) == EXPECTED_LEN, f"line length {len(LINE)} != {EXPECTED_LEN}"
    assert len(data) == EXPECTED_LEN, "byte length must equal char length (ASCII only)"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE and LINE.strip(), "entry must not be blank or padded"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "line sha mismatch"
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # verify after write
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "verify-after-write mismatch"
    assert (os.stat(path).st_mode & 0o777) == 0o644, "entry.txt mode must be 0644"
    assert hashlib.sha256(back).hexdigest() == EXPECTED_SHA256
    print(f"wrote {path}: {len(back)} bytes sha256={hashlib.sha256(back).hexdigest()}")

if __name__ == "__main__":
    main()
