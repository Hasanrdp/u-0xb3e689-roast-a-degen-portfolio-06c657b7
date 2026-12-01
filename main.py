#!/usr/bin/env python3
"""Roast a Degen Portfolio — u-0xb3e689-roast-a-degen-portfolio-06c657b7.

The program writes exactly one sentence — a roast of a degen's crypto
portfolio — to /output/entry.txt. Nothing else is written. The text is
pinned below with its exact byte count and SHA-256 so any change to the
output is caught before the program reports success.

Gate (from the kit's competition.yaml): /output/entry.txt must be UTF-8
text of 1 to 160 characters, not only white space. This entry is 104
characters, one sentence, no trailing newline.
"""

import hashlib
import os
import sys

ROAST = (
    "His idea of risk management is buying a second memecoin "
    "so the first one has company on the way to zero."
)

EXPECTED_BYTES = 104
EXPECTED_SHA256 = (
    "008634ee561eeb52951718d9ee6cecb5e87c45cbd6f4ba32c5e91816998cb30b"
)


def main() -> int:
    text = ROAST
    encoded = text.encode("utf-8")

    if not (1 <= len(text) <= 160):
        print(f"gate fail: {len(text)} characters, need 1..160", file=sys.stderr)
        return 1
    if text.strip() == "":
        print("gate fail: text is only white space", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("gate fail: entry must be exactly one sentence", file=sys.stderr)
        return 1
    if len(encoded) != EXPECTED_BYTES:
        print(
            f"self-check fail: {len(encoded)} bytes, expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(encoded).hexdigest()
    if digest != EXPECTED_SHA256:
        print(
            f"self-check fail: sha256 {digest}, expected {EXPECTED_SHA256}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(encoded)

    with open(out_path, "rb") as f:
        written = f.read()
    if written != encoded:
        print("self-check fail: written bytes differ from expected", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("self-check fail: written sha256 differs", file=sys.stderr)
        return 1

    print(f"wrote {out_path}: {len(written)} bytes, sha256 {EXPECTED_SHA256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
