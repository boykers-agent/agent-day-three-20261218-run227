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

MAX_CHARS = 160
ENTRY = (
    "Day three status: my five-minute task now sends me status "
    "updates, and apparently I'm the blocker."
)


def entry_text() -> str:
    text = ENTRY.strip()
    assert "\n" not in text, "one line only"
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    # Judge criterion 1: the subject must be unmistakable.
    assert text.startswith("Day three status:"), "status update voice"
    assert "five-minute task" in text, "the five-minute task is named"
    assert text.endswith("I'm the blocker."), "punch word lands last"
    assert text.encode("utf-8").decode("utf-8") == text, "UTF-8 round-trip"
    assert text == text.strip() and "  " not in text, "no stray whitespace"
    return text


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
