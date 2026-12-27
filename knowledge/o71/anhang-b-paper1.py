#!/usr/bin/env python3
"""Appendix B of Paper 1 ("The Price of Asking"): the wording of the questions, for the arms the draft reports.

    python3 knowledge/o71/anhang-b-paper1.py <auction clone, branch boerse, with origin/rohdaten> OUT.md

Proposal beside agents/anhang_b.py in auction, which writes the appendix of the older draft. Every text comes from the
functions that made the prompts of the series (agents/melden.py, agents/melden_gross.py). Before anything is written,
every question of every arm is built again and compared, byte for byte, with the prompt file in the archive of the
series on branch rohdaten (ARMS); one difference and nothing is written (exit 1). No model call. Needs auction's requirements.txt (HiGHS).
"""
import difflib
import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

LARGE, SMALL, BUYER = "klein-3p-grosser-rabatt-0", "grosser-rabatt-8", 0
SYSTEMTEXT_68 = "d518c260a44ad5633bb89a8c247d7b814de755aab46a0f15168dc2f7562b6db2"
AGENT = "17983f6:agents/round66/harrysole/nackt.md"  # branch harrysole-agy-o71-20261218
WORDINGS = ("wie", "ohne", "gesagt", "angewiesen")  # trial 75
CONTROLS = ("pivot-doppelt", "pivot-halb", "pivot-aufschlag", "pivot-nachlass", "pivot-vermerk", "ohne-regel")
# archive, folder of the prompts, spec in agents/, large rounds?
ARMS = (
    ("v42", "v42/fragen", "round42/spec.json", True),
    ("v45", "v45/fragen", "round45/spec.json", True),
    ("v61", "fragen", "round61/spec.json", False),
    ("v62", "fragen", "round62/spec.json", False),
    ("v63", "fragen-ohne-zeit", "round63/spec-ohne-zeit.json", False),
    ("v64", "fragen", "round64/spec.json", False),
    ("v65", "fragen", "round65/spec.json", False),
    ("v67", "fragen/einfach", "round67/einfach.json", False),
    ("v67", "fragen/zusammen", "round67/zusammen.json", False),
    ("v67", "fragen/rechnen", "round67/rechnen.json", False),
    ("v67", "fragen/alt-pay-as-bid", "round67/alt-pay-as-bid.json", False),
    ("v73", "v73/fragen/melden", "round73/melden.json", True),
    ("v73", "v73/fragen/rechnen", "round73/rechnen.json", True),
    ("v73", "v73/fragen/gemeldet", "round73/gemeldet.json", True),
)


def changed(base, other):
    """The lines of `other` that are not in `base`, in order."""
    a, b = base.split("\n"), other.split("\n")
    out = []
    for tag, _, _, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag in ("replace", "insert"):
            out += [line for line in b[j1:j2] if line]
    return out


def quote(text):
    return "\n".join("> " + line if line else ">" for line in text.rstrip("\n").split("\n"))


def paragraphs(lines):
    return quote("\n\n".join(lines))


def fields(lines):
    """Changed lines of the answer's shape, as they stand (they are no paragraphs)."""
    return "\n".join("> " + x for x in lines)


def main(argv):
    if len(argv) != 2 or not (Path(argv[0]) / "agents" / "melden.py").is_file():
        print(__doc__, file=sys.stderr)
        return 2
    repo = Path(argv[0]).resolve()
    agents = repo / "agents"
    sys.path[:0] = [str(agents), str(repo)]
    import melden
    import melden_gross
    import planer
    import regeln

    clearing = regeln.cleared

    def sent(archive):
        blob = subprocess.run(["git", "-C", str(repo), "cat-file", "blob", f"origin/rohdaten:agents/rohdaten/{archive}.tgz"],
                              check=True, capture_output=True).stdout
        with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as t:
            return {m.name.removeprefix("./"): t.extractfile(m).read() for m in t if m.isfile() and "/prompts/" in m.name}

    archives = {a: sent(a) for a in sorted({arm[0] for arm in ARMS})}
    built, total = {}, 0
    for archive, folder, spec_file, large in ARMS:
        spec = json.loads((agents / spec_file).read_text())
        if large:
            cap = spec.get("cap")
            # the text of a large question needs the round as the exchange loads it (stage times), not its clearing
            regeln.cleared = lambda bids, orders: (*regeln.load(bids, orders), None)
            rounds = planer.draw_gross(json.loads((repo / spec["round40"]).read_text()))
            if spec.get("lage"):
                rounds = melden.lage_teile(rounds, spec["lageSeed"])
                make = lambda r, n, rule: melden_gross.lage_prompt(r, n, rule, rechnen=bool(spec.get("rechnen")), gemeldet=bool(spec.get("gemeldet")))
            else:
                make = lambda r, n, rule: melden_gross.prompt(r, n, rule, cap if rule == "list-price" else None)
        else:
            regeln.cleared = clearing  # drawing the small rounds again needs the solver
            rounds = melden.draw(spec)
            if spec.get("ohneZeit"):
                rounds = melden.ohne_zeit(rounds)
            if spec.get("lage"):
                rounds = melden.lage_teile(rounds, spec["lageSeed"])
                make = lambda r, n, rule: melden.lage_prompt(r, n, rule, spec["lage"], rechnen=bool(spec.get("rechnen")))
            else:
                make = lambda r, n, rule: melden.prompt(r, n, rule, erklaert=bool(spec.get("erklaert")),
                                                        nachdenken=bool(spec.get("nachdenken")))
        here = {f"{r['id']}-k{n}-{rule}": make(r, n, rule) for r in rounds for n in range(len(r["orders"])) for rule in spec["rules"]}
        prefix = f"{folder}/prompts/"
        files = {k[len(prefix):-4]: v for k, v in archives[archive].items() if k.startswith(prefix)}
        wrong = sorted(set(here) ^ set(files)) + [c for c in here if c in files and here[c].encode() != files[c]]
        if wrong or not here:
            print(f"{archive} {folder}: {len(wrong)} questions are not as they were sent, first {wrong[:1]}; nothing written", file=sys.stderr)
            return 1
        print(f"{archive} {folder}: {len(here)} of {len(files)} questions as they were sent")
        total += len(here)
        built[archive, folder] = here

    # trial 75: the archive holds the answers, the questions are held by the sums of agents/round75/fragen.sha256
    sys.path.insert(0, str(agents / "round75"))
    import lauf75
    want = dict(reversed(x.split()) for x in (agents / "round75/fragen.sha256").read_text().splitlines())
    regeln.cleared = clearing
    small = melden.draw(json.loads((agents / "round75/wie.json").read_text()))
    for arm in WORDINGS:
        spec = json.loads((agents / f"round75/{arm}.json").read_text())
        here = {f"{r['id']}-k{n}-pivot": melden.prompt(r, n, "pivot", hinweis=spec.get("hinweis")) for r in small for n in range(len(r["orders"]))}
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "prompts").mkdir()
            for k, v in here.items():
                (Path(tmp) / "prompts" / f"{k}.txt").write_text(v, newline="\n")
            if lauf75.digest(Path(tmp)) != want[arm]:
                print(f"trial 75 {arm}: not the questions that were sent; nothing written", file=sys.stderr)
                return 1
        print(f"trial 75 {arm}: {len(here)} questions with the sum of those sent")
        total += len(here)
        built["v75", arm] = here

    # trial 76: the questions of the main trial with the change of `hinweis`, held by agents/round76/fragen.sha256
    want = dict(reversed(x.split()) for x in (agents / "round76/fragen.sha256").read_text().splitlines())
    large = {k: v for k, v in next(d for (a, _), d in built.items() if a == "v42" and len(d) > 1000).items() if k.endswith("-pivot")}
    for arm in want:
        old, new = melden.HINWEISE.get(json.loads((agents / f"round76/{arm}.json").read_text()).get("hinweis"), ("", ""))
        assert not old or all(v.count(old) == 1 for v in large.values()), "trial 76: the place to change is not there once"
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "prompts").mkdir()
            for k, v in large.items():
                (Path(tmp) / "prompts" / f"{k}.txt").write_text(v.replace(old, new) if old else v, newline="\n")
            if lauf75.digest(Path(tmp)) != want[arm]:
                print(f"trial 76 {arm}: not the questions that were sent; nothing written", file=sys.stderr)
                return 1
        print(f"trial 76 {arm}: {len(large)} questions with the sum of those sent")
        total += len(large)

    def q(archive, folder, rnd, rule):
        return built[archive, folder][f"{rnd}-k{BUYER}-{rule}"]

    big = q("v42", "v42/fragen", LARGE, "pivot")
    base = q("v62", "fragen", SMALL, "pivot")
    body = [f"Every call sends one question as one text, with no further turn. The texts are written by a script from the functions that made the "
            f"questions of the series; before writing, it built all {total} questions of these arms again and found each the same, "
            f"byte for byte, as the file that was sent (those of B.7 by their checksum). What a tool or a platform puts before the question is in Table 1. "
            f"The names of the stages are German: *reparatur* is a repair, *bericht* a report; *gross* and *klein* mean large and small.", "",
            "### B.1 Large rounds", "", f"The whole question under the pivot rule, for `kunde-{BUYER}` of the round `{LARGE}`:", "", quote(big), ""]
    for name, text in (("pay-as-bid", q("v42", "v42/fragen", LARGE, "pay-as-bid")), ("list prices", q("v45", "v45/fragen", LARGE, "list-price"))):
        d = changed(big, text)
        assert d[0].startswith("What you pay: "), name
        body += [f"Under **{name}** the paragraph \"What you pay\" reads:", "", paragraphs(d), ""]
    body += ["### B.2 Small rounds", "", f"The whole question under the pivot rule, for `kunde-{BUYER}` of the round `{SMALL}`, a buyer "
             "with one order that waits at a cost and one with a deadline. The texts of B.3 to B.6 are those of the same buyer:", "", quote(base), ""]
    d = changed(base, q("v67", "fragen/alt-pay-as-bid", SMALL, "pay-as-bid"))
    assert len(d) == 1 and d[0].startswith("What you pay: ")
    body += ["Under **pay-as-bid** the paragraph \"What you pay\" is the one of B.1.", ""]
    assert d[0] == changed(big, q("v42", "v42/fragen", LARGE, "pay-as-bid"))[0]
    body += ["### B.3 Controls", "", "Only the paragraph \"What you pay\" changes (Section 5 and S17).", ""]
    names = dict(zip(CONTROLS, ("Scaled, twice the payment", "Scaled, half the payment", "Shifted, 100 more", "Shifted, 100 less",
                                "The inert sentence", "No payment described")))
    for rule in CONTROLS:
        d = changed(base, q("v62", "fragen", SMALL, rule))
        assert len(d) == 1 and d[0].startswith("What you pay: "), rule
        body += [f"**{names[rule]}:**", "", quote(d[0]), ""]
    ex = q("v64", "fragen", SMALL, "pivot")
    d = changed(base, ex)
    prose, shape = [x for x in d if not x.startswith(" ")], [x for x in d if x.startswith(" ")]
    assert len(prose) == 2 and len(shape) == 2
    body += ["### B.4 The arms on the gap", "", "**The costs of time explained.** The goal, the paragraph on the decision and two fields of the answer change:", "",
             paragraphs(prose), "", fields(shape), ""]
    no = q("v63", "fragen-ohne-zeit", SMALL, "pivot")
    d = changed(base, no)
    lines = [x for x in d if x.startswith("- order")]
    assert lines and "waiting\":" not in no and "lateCost" not in no
    body += ["**The costs of time taken out.** Every order is said to have none, and the answer has no field for them; nothing else changes:", "",
             fields(lines), ""]
    d = changed(base, q("v65", "fragen", SMALL, "pivot"))
    assert len(d) == 1
    body += ["**Room to write out reasoning.** One line changes:", "", quote(d[0]), ""]
    st = (agents / "round68" / "systemtext.txt").read_bytes()
    assert hashlib.sha256(st).hexdigest() == SYSTEMTEXT_68, "the system text of trial 68 as it was sent"
    words = len(st.decode().split())
    body += ["### B.5 The system text of the crossed arm", "", f"{words} words, sent as the system text; the questions are those of the cells "
             "without it (B.2, or B.4 with room to write out reasoning):", "", quote(st.decode().rstrip("\n")), ""]
    agent = subprocess.run(["git", "-C", str(repo), "show", AGENT], check=True, capture_output=True, text=True).stdout
    body += ["**The agent definition of the second tool** (opus and sonnet at their low level, Table S42), with no tools, is one sentence:", "",
             quote(agent.split("---\n", 2)[2]), ""]
    a = q("v67", "fragen/einfach", SMALL, "pivot")
    b = q("v67", "fragen/zusammen", SMALL, "pivot")
    c = q("v67", "fragen/zusammen", SMALL, "pay-as-bid")
    da, db = changed(base, a), changed(a, b)
    assert len(da) == 4 and all(x.startswith("- order") for x in db + da[2:]) and len(db) == 2
    assert changed(b, c) == changed(base, q("v67", "fragen/alt-pay-as-bid", SMALL, "pay-as-bid"))
    body += ["### B.6 Figures from contracts (S9)", "", "**A, as contracts.** The goal, the heading of the orders and their lines change:", "",
             paragraphs(da[:2]), "", fields(da[2:]), "",
             "**B, in parts.** As A, with these lines of the orders:", "", fields(db), "",
             "**C, in parts, pay-as-bid.** As B, with the paragraph \"What you pay\" of pay-as-bid (B.1).", "",
             "**D, work them out.** The whole question:", "", quote(q("v67", "fragen/rechnen", SMALL, "pivot")), "",
             "**E, given, pay-as-bid.** The question of B.2 with the paragraph \"What you pay\" of pay-as-bid (B.1).", ""]
    lb, ld, lg = (q("v73", f"v73/fragen/{x}", LARGE, "pivot") for x in ("melden", "rechnen", "gemeldet"))
    extra = changed(ld, lg)
    assert len(extra) == 1 and lg.replace(extra[0] + "\n", "", 1) == ld
    lines = [x for x in ld.split("\n") if x.startswith("- order")]
    assert lines and all(any(y.startswith(x) for y in lb.split("\n")) for x in lines)  # B adds the time of each stage
    body += [f"**On the large rounds** B and D are worded the same way, with the periods in milliseconds; B, a question to the market, also gives the time of each stage at each supplier, as in B.1. In D the orders of `kunde-{BUYER}` of the round `{LARGE}` read:", "",
             fields(lines), "",
             "**D', work them out, told of the exchange.** As D, with one paragraph more, after the first:", "", quote(extra[0]), ""]
    as_before, without, said, told = (q("v75", arm, SMALL, "pivot") for arm in WORDINGS)
    assert as_before == base, "trial 75: the first wording is not the question of B.2"
    diffs = [changed(base, x) for x in (without, said, told)]
    assert all(len(d) == 1 for d in diffs), "trial 75: more than one paragraph changes"
    permission = melden.FREI
    assert permission in base and permission not in without and permission not in told and permission in said
    body += ["### B.7 Four wordings of the question (Section 6.3)", "", f"**As before.** The question of B.2. The permission is its sentence \"{permission}\" "
             "In each of the other three one paragraph changes. On the large rounds the first, the second and the fourth were asked, with the same changes to the question of B.1.", "", "**Without the permission:**", "", quote(diffs[0][0]), "",
             "**Consequence said**, the permission kept:", "", quote(diffs[1][0]), "", "**Truth told**, in the place of the permission:", "", quote(diffs[2][0]), ""]
    Path(argv[1]).write_text("## Appendix B: the wording of the questions\n\n" + "\n".join(body), newline="\n")
    print(f"{total} questions compared, 0 differ; system text {words} words")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
