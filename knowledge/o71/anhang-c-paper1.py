#!/usr/bin/env python3
"""Appendix C of Paper 1: the intervals for Tables 2 to 4, S3a, S39 and S40, printed by agents/intervalle.py in auction (branch boerse); the
second part of Table C.5 and Tables C.10 and C.11 by agents/zaehlweise.py there.

    python3 knowledge/o71/anhang-c-paper1.py <auction clone> OUT.md
    python3 knowledge/o71/anhang-c-paper1.py <auction clone> --entwurf entwurf-paper1.md [zusatz-paper1.md]

The first form writes the English part (put into anhang-c-paper1.md with tools/anhang-einsetzen.py). The second checks
that every row of Table 4 stands in one of the files as printed (L#39, L#53; Qwen4-35B-A3B in the supplement); exit 1 if not. No model calls.
"""
import subprocess
import sys
from pathlib import Path

TABLES = (
    ("tab4", "C.1", "Table 2 with intervals: the large rounds"),
    ("tab5", "C.2", "Table 3 with intervals: the loss of the eight under the pivot rule and its parts; the last two columns are the "
                    "difference of the two parts and where its interval lies"),
    ("strict", "C.3", "The 16 differences of the eight in Table 4, with intervals that hold all at once in 95 % (Bonferroni: each at the level "
                       "1 - 0.05/16). The first four models of Table 4 are not among them, because the sign of their differences is fixed (Table 4), "
                       "nor is Qwen4-35B-A3B, the check outside the eight"),
    ("runs", "C.4", "To Section 6.2: the differences of Table 4 in each run alone, and list prices less pay-as-bid over all runs with its interval"),
    ("down", "C.5", "To Sections 6.1 and 6.2: valid answers that understate a cost of time or a worth of at least one order"),
    ("queue", "C.6", "To Sections 6.1 and 6.2 and to S18: the surplus under each rule less that of the informed queue, on the same rounds, each round counted once"),
    ("tab3", "C.7", "Table S39 with intervals: the eight on the small rounds under the pivot rule. The cells of qwen3-235b with room to reason are a "
                    "selection: 60 of its 222 answers there are invalid"),
    ("tab3b", "C.8", "Table S3a with intervals: true statements in the four arms of the crossed trial, of the valid answers (invalid answers: see Table S3a)"),
    ("tab2", "C.9", "Table S40 with intervals: the small rounds"),
)
ZWEITER = ("Differences in points behind two counts of the text, for the eight. First and second: list prices less the pivot rule, of the "
           "shares above (Section 6.2). Third: the share of answers that keep every cost of time less the share that keep every worth, under "
           "the pivot rule (Section 6.1)")
MEHR = (("| model | small rounds:", "C.10", "To Section 6.1: the loss by the costs of time alone and by the worths alone on the 30 small rounds "
         "under the pivot rule, and their difference; the last entry says where the interval lies"),
        ("| model | departing costs", "C.11", "To Section 6.1: the stated costs of waiting that depart from the true one on the large rounds under "
         "the pivot rule, and those of them stated as 0"))
WORTLAUT = {  # trial 75: name of the difference in auswertung75.py -> column
    "said less as before": "consequence said less as before", "without less as before": "without the permission less as before",
    "told less as before": "truth told less as before", "told less said": "truth told less consequence said", "told less without": "truth told less without the permission"}


def wortlaute(auction):
    """Tables C.12 and C.13: the differences between the wordings, read from the tables that round75/auswertung75.py prints."""
    out = subprocess.run([sys.executable, str(Path(auction) / "agents/round75/auswertung75.py")], capture_output=True, text=True, check=True).stdout
    werte, kopf = {"share": {}, "surplus": {}}, []
    for z in out.split("\n"):
        if z.startswith("| model"):
            kopf = [x.strip() for x in z.strip("| ").split("|")]
            art = "surplus" if "surplus: " in z else "share"
        elif z.startswith("| ") and kopf:
            zellen = [x.strip() for x in z.strip("| ").split("|")]
            for k, v in zip(kopf[1:], zellen[1:]):
                name = k.removeprefix("surplus: ").removesuffix(", points")
                if name in WORTLAUT:
                    werte[art].setdefault(name, {})[zellen[0]] = v.split(" [")[0]
    offen = {}
    for z in out.split("\n"):
        name, _, rest = z.partition(": ")
        art, name = ("surplus", name.removeprefix("surplus, ")) if name.startswith("surplus, ") else ("share", name)
        if name in WORTLAUT and "zero" in rest:
            offen[art, name] = {m for m in werte[art][name] if f"{m} (not with all 8 at once)" in rest}
    tab = []
    for art in ("share", "surplus"):
        namen = [n for n in WORTLAUT if n in werte[art]]
        modelle = list(werte[art][namen[0]])
        assert len(modelle) == 8 and all(list(werte[art][n]) == modelle for n in namen), (art, namen)
        zeilen = ["| model | " + " | ".join(WORTLAUT[n] for n in namen) + " |", "|---|" + "---|" * len(namen)]
        for m in modelle:
            zeilen.append(f"| {m} | " + " | ".join(werte[art][n][m] + (" \u2021" if m in offen.get((art, n), ()) else "") for n in namen) + " |")
        tab.append((namen, zeilen, [n for n in namen if (art, n) not in offen]))
    return tab


KOPF = ("| model | a cost of time understated | a worth understated | costs of time kept less worths kept |", "|---|---|---|---|")
INTRO = """The rounds are drawn again with replacement (40 000 draws, the same for every model and column of a table); the answers and
runs of a round stay together, because its buyers share suppliers and setting. Each cell gives the number of the table in the
text and the 2.5 % and 97.5 % points. The answers are held fixed, so what a further run of the same round would change is not in
the intervals; where every answer of a cell is the same, the interval has no width, which does not say that a further answer
could not differ. Tables C.1 and C.2 belong to Tables 2 and 3 of the text, Table C.3 to Table 4, Tables C.4 and C.5 to
Sections 6.1 and 6.2, Table C.6 to Sections 6.1 and 6.2 and to S18, Tables C.7 to C.9 to Tables S39, S3a and S40, Tables C.10 and C.11 to Section 6.1, and Tables C.12 and C.13 to Section 6.3. Only Table C.3 is adjusted for several comparisons; Tables C.12 and C.13 mark what an adjustment changes."""


def main(argv):
    if len(argv) not in (2, 3, 4) or (len(argv) > 2 and argv[1] != "--entwurf"):
        print(__doc__, file=sys.stderr)
        return 2
    r = subprocess.run([sys.executable, str(Path(argv[0]) / "agents" / "intervalle.py")], capture_output=True, text=True, check=True)
    t = {b.split("\n", 1)[0]: b.split("\n", 1)[1] for b in r.stdout.strip().split("\n\n")}
    if len(argv) > 2:
        text = "\n".join(Path(f).read_text() for f in argv[2:])
        missing = [x for x in t["rules"].split("\n") if x not in text]
        print(f"draft: {len(missing)} lines of Table 4 missing, first {missing[0]}" if missing else "draft: Table 4 stands there as printed")
        return 1 if missing else 0
    out = ["## Appendix C: intervals for Tables 2 to 4, S3a, S39 and S40, the comparison of the rules and the wordings of the question", "", INTRO, ""]
    z = subprocess.run([sys.executable, str(Path(argv[0]) / "agents" / "zaehlweise.py")], capture_output=True, text=True, check=True).stdout
    zeilen = [x[:x.index("| kept ")] + "|" for x in z.split("\n") if "| kept " in x]
    zeilen = [x.replace(": below zero", "").replace(": above zero", "").replace(": zero inside", "") for x in zeilen]
    if len(zeilen) != 8:
        print(f"zaehlweise.py: {len(zeilen)} rows instead of 8", file=sys.stderr)
        return 1
    for key, nr, title in TABLES:
        out += [f"**Table {nr}.** {title}.", "", t[key], ""]
        if key == "down":
            out += [f"**Table {nr}, second part.** {ZWEITER}.", "", *KOPF, *zeilen, ""]
    for marke, nr, title in MEHR:
        block = [b for b in z.split("\n\n") if b.startswith(marke)]
        if len(block) != 1:
            print(f"zaehlweise.py: {len(block)} tables for {nr} instead of 1", file=sys.stderr)
            return 1
        out += [f"**Table {nr}.** {title}.", "", block[0].strip(), ""]
    (n1, share, ohne1), (n2, surplus, ohne2) = wortlaute(argv[0])
    assert not ohne1 and ohne2 == ["told less as before"], (ohne1, ohne2)
    out += ["**Table C.12.** To Section 6.3: true statements of the eight on the small rounds in the four wordings of the question, differences in points. "
            "\u2021: the interval does not hold zero, but it does with the 8 comparisons of the column tested at once.", "", *share, "",
            "**Table C.13.** To Section 6.3: the surplus in the same trial, in % of the optimum, differences in points, over the rounds with a run in which every "
            "answer is valid in both wordings, each round counted once. \u2021 as in Table C.12 (not calculated for truth told less as before).", "", *surplus, ""]
    Path(argv[1]).write_text("\n".join(out), newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
