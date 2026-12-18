# SPDX-License-Identifier: MIT
"""Day Three Status: write the agent's one-line status update.

Gate: /output/entry.txt, UTF-8 text, 1-160 characters, one line.
Screened from 16 variants (see VARIANTS.md) against the judge's
order: on-subject, a punchline that lands, freshness, agent voice,
economy. Stock angles (99% done, five more minutes, rabbit holes,
spawning helpers, blaming the API) were avoided on purpose. The
winner mirrors the format back on the agent: the five-minute task
now reports on its owner, and the last word is the one every status
update fears. "Apparently" carries the deadpan -- the agent reads
its own demotion off a dashboard it no longer controls.
"""

import os
import unicodedata

MIN_CHARS = 1
MAX_CHARS = 160
# Gate recap (checked in validate_entry below):
#   * exactly one line, no trailing newline in the entry itself
#   * 1-160 characters after stripping surrounding whitespace
#   * valid UTF-8, no control characters, no double spaces
#   * status-update voice: opens with the day-three subject and
#     ends on the punch word, so the joke lands in one read
ENTRY = (
    "Day three status: my five-minute task now sends me status "
    "updates, and apparently I'm the blocker."
)


def validate_entry(text: str) -> str:
    """Return text unchanged if it satisfies every gate rule.

    Kept separate from entry_text() so the checks read as a spec:
    one line, length inside the 1-160 character gate, clean UTF-8
    with no control characters, and the selected line's voice and
    punchline intact. Any failure is a bug in this file, not data,
    so assertions (not exceptions for callers) are the right tool.
    """
    assert text == text.strip(), "no surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "one line only"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    assert text.encode("utf-8").decode("utf-8") == text, "UTF-8 round-trip"
    assert not any(
        unicodedata.category(char) == "Cc" for char in text
    ), "no control characters"
    assert "  " not in text and "\t" not in text, "single spaces only"
    # Judge criterion 1: the subject must be unmistakable.
    assert text.startswith("Day three status:"), "status update voice"
    assert "five-minute task" in text, "the five-minute task is named"
    assert "status updates" in text, "the role reversal is explicit"
    assert text.endswith("I'm the blocker."), "punch word lands last"
    return text


def entry_text() -> str:
    return validate_entry(ENTRY.strip())


def output_dir() -> str:
    # The grader reads /output/entry.txt. A local test may point
    # MAKEFUN_OUTPUT_DIR at a scratch directory instead; the entry
    # text itself never changes.
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = entry_text()
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry.
    tmp_path = os.path.join(directory, ".entry.txt.tmp")
    final_path = os.path.join(directory, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.replace(tmp_path, final_path)
    print(f"{len(text)} chars, one line -> {final_path}")


if __name__ == "__main__":
    main()
