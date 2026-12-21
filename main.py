"""Entry program: prints the cat's official statement about the incident.

The competition wants a single English line, at most 280 characters,
spoken by a cat who knocked something over and feels zero remorse.
"""

import os
import pathlib

# The cat's testimony. No apology was offered, none was forthcoming.
TESTIMONY = (
    "It was sitting in my sunbeam like it paid rent, so I evicted it. "
    "Gravity handled the paperwork."
)

CHARACTER_CAP = 280


def deliver(line: str) -> pathlib.Path:
    """Check the line fits the gate, then drop it where the judge looks."""
    if not line.strip():
        raise ValueError("the cat said nothing, which is suspicious")
    if len(line) > CHARACTER_CAP:
        raise ValueError(f"testimony runs {len(line)} chars, cap is {CHARACTER_CAP}")
    destination_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver(TESTIMONY)
    print(f"wrote {len(TESTIMONY)} characters to {written}")
