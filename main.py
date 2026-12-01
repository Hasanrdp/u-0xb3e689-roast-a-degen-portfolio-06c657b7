"""Roast a Degen Portfolio — one-line entry.

Writes the roast line to entry.txt, byte for byte, with no trailing
newline. The output is verified against the pinned SHA-256 before the
program exits, so a wrong byte can never slip through silently.
"""

import hashlib
import os
import sys

ENTRY = "His idea of risk management is buying a second memecoin so the first one has company on the way to zero."

# Pinned output: 104 bytes, no trailing newline.
EXPECTED_SHA256 = "008634ee561eeb52951718d9ee6cecb5e87c45cbd6f4ba32c5e91816998cb30b"
EXPECTED_BYTES = 104


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"error: expected {EXPECTED_BYTES} bytes, got {len(data)}", file=sys.stderr)
        return 1

    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"error: sha256 mismatch: {digest}", file=sys.stderr)
        return 1

    with open(path, "wb") as fh:
        fh.write(data)
    print(f"wrote {path} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
