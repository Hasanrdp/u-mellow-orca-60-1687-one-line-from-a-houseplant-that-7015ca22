"""One line from a houseplant that has given up."""

import hashlib
import os

LINE = (
    "You water the new fern on a schedule and me on guilt; "
    "I've stopped pretending I'm going to survive it."
)

# Pinned output: 102 characters plus a trailing newline, 103 bytes total.
EXPECTED_BYTES = 103
EXPECTED_SHA256 = "ecead1dfea58eed14aab323f5a87608973236f764317374f0f58e0c8dff2167a"


def main() -> None:
    data = (LINE + "\n").encode("utf-8")
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert len(data) == EXPECTED_BYTES, "unexpected output byte count"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "output hash drifted"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
