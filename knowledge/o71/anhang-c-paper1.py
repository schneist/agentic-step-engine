#!/usr/bin/env python3
"""Appendix C of Paper 1: the intervals for Tables 2 to 5, printed by agents/intervalle.py in auction (branch boerse).

    python3 knowledge/o71/anhang-c-paper1.py <auction clone> OUT.md
    python3 knowledge/o71/anhang-c-paper1.py <auction clone> --entwurf entwurf-paper1.md

The first form writes the English part (put into anhang-c-paper1.md with tools/anhang-einsetzen.py). The second checks
that every row of Table 4b stands in the draft as printed (L#39, L#53); exit 1 if not. No model calls.
"""
import subprocess
import sys
from pathlib import Path

TABLES = (
    ("tab2", "C.1", "Table 2 with intervals: the small rounds"),
    ("tab3", "C.2", "Table 3 with intervals: the eight on the small rounds under the pivot rule. The cells of qwen3-235b with room to reason are a "
                    "selection: 60 of its 222 answers there are invalid"),
    ("tab3b", "C.3", "Table 3b with intervals: own orders in the four cells of the crossed arm, of the valid answers (invalid answers: see Table 3b)"),
    ("tab4", "C.4", "Table 4 with intervals: the large rounds"),
    ("tab5", "C.5", "Table 5 with intervals: the loss of the eight under the pivot rule and its parts; the last two columns are the "
                    "difference of the two parts and where its interval lies"),
    ("strict", "C.6", "The 16 differences of the eight in Table 4b, with intervals that hold all at once in 95 % (Bonferroni: each at the level "
                       "1 - 0.05/16). The four models of the tools are not among them, because the sign of their differences is fixed (Table 4b), "
                       "nor is Qwen4-35B-A3B, the check outside the eight"),
    ("queue", "C.7", "To Section 6.3: the surplus under each rule less that of the queue, on the same rounds, each round counted once"),
    ("runs", "C.8", "To Section 6.3: the differences of Table 4b in each run alone, and list prices less pay-as-bid over all runs with its interval"),
    ("down", "C.9", "To Section 6.3: valid answers that understate a cost of time or a worth of at least one order"),
)
INTRO = """The rounds are drawn again with replacement (40 000 draws, the same for every model and column of a table); the answers and
runs of a round stay together, because its buyers share suppliers and setting. Each cell gives the number of the table in the
text and the 2.5 % and 97.5 % points. The answers are held fixed, so what a further run of the same round would change is not in
the intervals; where every answer of a cell is the same, the interval has no width, which does not say that a further answer
could not differ. Tables C.1 to C.5 belong to Tables 2, 3, 3b, 4 and 5 of the text, Table C.6 to Table 4b, and Tables C.7 to
C.9 to Section 6.3. Only Table C.6 is adjusted for several comparisons."""


def main(argv):
    if len(argv) not in (2, 3) or (len(argv) == 3 and argv[1] != "--entwurf"):
        print(__doc__, file=sys.stderr)
        return 2
    r = subprocess.run([sys.executable, str(Path(argv[0]) / "agents" / "intervalle.py")], capture_output=True, text=True, check=True)
    t = {b.split("\n", 1)[0]: b.split("\n", 1)[1] for b in r.stdout.strip().split("\n\n")}
    if len(argv) == 3:
        text = Path(argv[2]).read_text()
        missing = [x for x in t["rules"].split("\n") if x not in text]
        print(f"draft: {len(missing)} lines of Table 4b missing, first {missing[0]}" if missing else "draft: Table 4b stands there as printed")
        return 1 if missing else 0
    out = ["## Appendix C: intervals for Tables 2 to 5 and the comparison of the rules", "", INTRO, ""]
    for key, nr, title in TABLES:
        out += [f"**Table {nr}.** {title}.", "", t[key], ""]
    Path(argv[1]).write_text("\n".join(out), newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
