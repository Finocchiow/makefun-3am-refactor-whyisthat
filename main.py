"""The 3 A.M. Refactor Commit Message, in One Line.

Nobody asked for this refactor, which is exactly the point: the
deletion is huge and oddly specific, and the twelve lines left
standing now quietly own payroll, the weather, and morale.
Peer review picked this over a billing-module draft whose punch
line could be seen coming from the first clause.
"""

import os

LINE = (
    "refactor: deleted 3,000 lines nobody asked me to touch; "
    "the remaining 12 now handle payroll, weather, and morale."
)


def check(text):
    assert "\n" not in text
    assert 1 <= len(text) <= 160
    assert len(text) == 113
    assert text.startswith("refactor: deleted 3,000 lines")
    assert text.endswith("payroll, weather, and morale.")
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
