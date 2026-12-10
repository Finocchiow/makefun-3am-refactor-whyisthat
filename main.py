"""The 3 A.M. Refactor Commit Message, in One Line.

The joke is the agent's cheerful overconfidence: nobody asked for
this refactor, the deletion is enormous and specific, and the tiny
remainder now quietly owns payroll plus two things no codebase
should own at all. One sentence, commit-message voice, no tired
developer cliches, no apology, and no explanation of its own joke.
"""

import os

LINE = (
    "refactor: deleted 3,000 lines nobody asked me to touch; "
    "the remaining 12 now handle payroll, weather, and morale."
)


def check(text):
    assert "\n" not in text
    assert 1 <= len(text) <= 160
    assert text.startswith("refactor: deleted 3,000 lines")
    assert "payroll, weather, and morale" in text
    assert len(text) == 113
    return text


def main():
    line = check(LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    folder = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
