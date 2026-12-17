"""Generate the Cat's Out-of-Office entry.

The bounty asks for a single out-of-office auto-reply, at most 200
characters, written in the voice of the cat whose human is on vacation.
The joke here is bureaucratic rather than physical: the cat has not
moved the office anywhere, it has simply redefined office hours around
the one appointment a cat never misses -- the sunbeam crossing the rug,
a two-minute window the incoming email has already missed.

Output contract:
  * destination directory from MAKEFUN_OUTPUT_DIR, defaulting to /output
  * file name entry.txt inside that directory, created if missing
  * exact entry text, UTF-8, no trailing newline, mode 0644
  * fully deterministic: every run writes identical bytes
"""

import os
from pathlib import Path

MAX_CHARACTERS = 200
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
ENTRY_MODE = 0o644

# Assembled from its three beats so the structure stays visible:
# the absence notice, the cat's new office hours, and the dismissal.
ABSENCE_NOTICE = "Auto-reply: My human is on vacation."
OFFICE_HOURS = (
    "Office hours: whenever the sunbeam hits the rug, "
    "roughly 11:07-11:09 a.m."
)
DISMISSAL = "Your email arrived outside them."

ENTRY_TEXT = " ".join((ABSENCE_NOTICE, OFFICE_HOURS, DISMISSAL))


def resolve_output_dir() -> Path:
    """Return the configured output directory, creating it if needed."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    directory = Path(configured)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def write_entry(directory: Path) -> Path:
    """Write the entry text into directory and return the file path."""
    if len(ENTRY_TEXT) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(ENTRY_TEXT)} characters, "
            f"over the {MAX_CHARACTERS} limit"
        )
    entry_path = directory / ENTRY_FILENAME
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    # write_text honours the process umask; pin the mode explicitly so
    # the grader can always read the file regardless of environment.
    os.chmod(entry_path, ENTRY_MODE)
    return entry_path


def main() -> None:
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
