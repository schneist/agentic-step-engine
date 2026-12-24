#!/usr/bin/env bash
# Trials 61, 42, 45 and 67 once more with haiku, sonnet and opus, without the tool's system text (ASE_SYSTEMTEXT="") and
# in an account without an organisation's guidelines: what trial 63 B did not repeat. See CLAUDE_O71_20261222.md.
#   harrysole-ohne-texte.sh fragen AUCTION OUT   the questions as they were sent, from the archives on origin/rohdaten (no call)
#   harrysole-ohne-texte.sh probe  AUCTION OUT   every text once per model: 27 calls
#   harrysole-ohne-texte.sh serie  AUCTION OUT   3624 calls, part after part; a second start asks only what is missing
# Parts: kontrollen (3 runs), gross (123 buyers, pay-as-bid and list prices), vertraege-A, -BC, -D (1 run each).
# With a fourth argument "rest" (CLAUDE_O71_20261224.md): what trials 63 B and 69 left out, 12 probe calls and 4914 calls:
# klein-bid (trial 35: pay-as-bid on the small rounds, 3 runs), rest-pivot, rest-bid, rest-liste (trials 42 and 45: the
# other 472 buyers of the large rounds, 1 run each).
# One process per model. Every part runs under agents/kostenwaechter.py; its first refusal by the account's limit or its
# limit in USD ends the part, and no further part starts (exit 1). probe and serie: start under ase tools/lauf.sh with
# ASE_KOSTEN and ASE_VERBRAUCH ('YYYY-MM-DD HH:MM, Sitzung N %, Woche N %', the reading of /usage just before, L#84).
# probe and serie also check the text before the question (tools/vorspann-probe.py, L#125): the input tokens of each probe
# call against the same question in the archive, which had the tool's text and the guidelines, less the difference that
# trials 63 B and 69 measured per model. 100 tokens apart or more: probe ends with exit 1, serie does not start (exit 2).
set -u
[ $# -eq 3 ] || { [ $# -eq 4 ] && [ "$4" = rest ]; } || { sed -n '2,16p' "$0" >&2; exit 2; }
art=$1; A=$(cd "$2/agents" && pwd) || exit 2; mkdir -p "$3"; out=$(cd "$3" && pwd); f=$out/fragen
teile="kontrollen gross vertraege-A vertraege-BC vertraege-D"; [ $# -eq 4 ] && teile="klein-bid rest-pivot rest-bid rest-liste"
T=$(cd "$(dirname "$0")/../../tools" && pwd) || exit 2
vorspann() { python3 "$T/vorspann-probe.py" --abzug haiku=3723,sonnet=2921,opus=2995 "$out/probe" "$f/vergleich"; }
if [ "$art" = fragen ]; then
  rm -rf "$f.neu"; mkdir -p "$f.neu"; cd "$f.neu" || exit 1
  hole() { mkdir -p "$1" && git -C "$A" cat-file blob "origin/rohdaten:agents/rohdaten/$2.tgz" > "$1.tgz" \
             && tar xzf "$1.tgz" -C "$1" "${@:3}" && rm "$1.tgz" || { echo "$2: archive or folder ${*:3} missing (git fetch origin rohdaten)" >&2; exit 1; }; }
  hole v42 v42 v42/fragen v42/serie; hole v45 v45 v45/fragen v45/serie
  if [ $# -eq 4 ]; then hole v35 v35 v35/fragen v35/serie; else hole v61 v61 fragen serie; hole v67 v67 fragen serie; fi
  python3 - "$A" "$teile" <<'PY' || exit 1
import json, shutil, sys
from pathlib import Path
kaeufer = {c.removesuffix("-pivot") for c in (Path(sys.argv[1]) / "round63/faelle-gross-pivot-16.txt").read_text().split()}
quellen = {"kontrollen": [("v61/fragen", lambda c: c["rule"] in ("pivot-vermerk", "pivot-doppelt", "pivot-halb"))],
           "gross": [("v42/v42/fragen", lambda c: c["rule"] == "pay-as-bid" and c["id"].removesuffix("-pay-as-bid") in kaeufer),
                     ("v45/v45/fragen", lambda c: c["id"].removesuffix("-list-price") in kaeufer)],
           "vertraege-A": [("v67/fragen/einfach", lambda c: True)], "vertraege-BC": [("v67/fragen/zusammen", lambda c: True)],
           "vertraege-D": [("v67/fragen/rechnen", lambda c: True)],
           "klein-bid": [("v35/v35/fragen", lambda c: c["rule"] == "pay-as-bid")],
           "rest-pivot": [("v42/v42/fragen", lambda c: c["rule"] == "pivot" and c["id"].removesuffix("-pivot") not in kaeufer)],
           "rest-bid": [("v42/v42/fragen", lambda c: c["rule"] == "pay-as-bid" and c["id"].removesuffix("-pay-as-bid") not in kaeufer)],
           "rest-liste": [("v45/v45/fragen", lambda c: c["id"].removesuffix("-list-price") not in kaeufer)]}
# where the archives keep the answers to these questions, for the comparison of the tokens before the question
serien = {"v61/fragen": "v61/serie", "v42/v42/fragen": "v42/v42/serie", "v45/v45/fragen": "v45/v45/serie", "v35/v35/fragen": "v35/v35/serie",
          "v67/fragen/einfach": "v67/serie/A", "v67/fragen/zusammen": "v67/serie/BC", "v67/fragen/rechnen": "v67/serie/D"}
soll = {"kontrollen": 222, "gross": 246, "vertraege-A": 74, "vertraege-BC": 148, "vertraege-D": 74,
        "klein-bid": 74, "rest-pivot": 472, "rest-bid": 472, "rest-liste": 472}
for teil in sys.argv[2].split():
    qs, cases = quellen[teil], []
    (Path(teil) / "prompts").mkdir(parents=True)
    for ordner, nimm in qs:
        for c in json.loads((Path(ordner) / "cases.json").read_text())["cases"]:
            if nimm(c):
                cases.append(c)
                shutil.copy(Path(ordner) / "prompts" / f"{c['id']}.txt", Path(teil) / "prompts")
                if c["rule"] not in {d["rule"] for d in cases[:-1]}:   # the case the probe asks
                    for m in ("haiku", "sonnet", "opus"):
                        lauf = Path(m) / c["id"] / "run-1"
                        (Path("vergleich") / teil / lauf).mkdir(parents=True)
                        shutil.copy(Path(serien[ordner]) / lauf / "result.json", Path("vergleich") / teil / lauf)
    assert len(cases) == soll[teil] == len(list((Path(teil) / "prompts").iterdir())), (teil, len(cases))
    (Path(teil) / "cases.json").write_text(json.dumps({"cases": cases}))   # for vollstaendig.py; the evaluation takes the archives'
    print(teil, len(cases), "questions")
PY
  rm -rf v35/v35/serie v42/v42/serie v45/v45/serie v61/serie v67/serie   # the few results needed are in vergleich
  rm -rf "$f"; mv "$f.neu" "$f"; exit 0
fi
case "$art" in probe|serie) ;; *) echo "fragen, probe or serie" >&2; exit 2 ;; esac
[ -n "${ASE_LAUF:-}" ] && [ -n "${ASE_KOSTEN:-}" ] || { echo "start it with ase tools/lauf.sh and ASE_KOSTEN" >&2; exit 2; }
[ -f "$f/${teile##* }/cases.json" ] || { echo "$f missing: first $0 fragen" >&2; exit 2; }
python3 - "${ASE_VERBRAUCH:-}" <<'PY' || exit 2
import datetime, re, sys
m = re.fullmatch(r"(\d{4}-\d\d-\d\d \d\d:\d\d), Sitzung \d{1,3} %, Woche \d{1,3} %", sys.argv[1])
alter = (datetime.datetime.now() - datetime.datetime.strptime(m[1], "%Y-%m-%d %H:%M")).total_seconds() / 60 if m else 999
if not -1 <= alter <= 60:
    sys.exit("ASE_VERBRAUCH missing, not 'YYYY-MM-DD HH:MM, Sitzung N %, Woche N %' or older than 60 minutes")
PY
[ "$art" = probe ] || vorspann || { echo "the probe in $out/probe is missing or had another text before the question; no series (L#125)" >&2; exit 2; }
export ASE_SYSTEMTEXT=""
echo "vorher $ASE_VERBRAUCH; Start $(date '+%F %H:%M') ($art)" >> "$out/verbrauch-$art.txt"
rc=0
for teil in $teile; do
  s=$out/$art/$teil; n=1; mkdir -p "$s"
  case $teil in kontrollen) grenze=30; [ "$art" = serie ] && n=3 ;; gross) grenze=13 ;;
    klein-bid) grenze=14; [ "$art" = serie ] && n=3 ;; rest-pivot) grenze=16 ;; rest-bid) grenze=31 ;; rest-liste) grenze=26 ;;
    vertraege-BC) grenze=10 ;; *) grenze=5 ;; esac
  if [ "$art" = probe ]; then
    grenze=1
    faelle=$(python3 -c 'import json,sys
d={}
for c in json.load(open(sys.argv[1]))["cases"]: d.setdefault(c["rule"], c["id"])
print(*d.values())' "$f/$teil/cases.json")
  else faelle=$(python3 -c 'import json,sys; print(*(c["id"] for c in json.load(open(sys.argv[1]))["cases"]))' "$f/$teil/cases.json"); fi
  rm -f "$s/budget.ende" "$s/budget.stop"
  python3 "$A/kostenwaechter.py" "$s" 0 "$grenze" > "$s/waechter.txt" 2>&1 & w=$!
  pids=()
  for m in haiku sonnet opus; do bash "$A/melden.sh" "$n" "$s" "$f/$teil" "$m" $faelle > "$s/log-$m.txt" 2>&1 & pids+=($!); done
  for p in "${pids[@]}"; do wait "$p" || rc=1; done
  touch "$s/budget.ende"; wait "$w" || rc=1
  echo "$teil: $(find "$s" -name result.json | wc -l) result.json; $(cat "$s/waechter.txt")"
  [ $rc -eq 0 ] || { echo "$teil did not end cleanly; no further part. In the next window start again under a new name" >&2; break; }
  [ "$art" = probe ] || python3 "$A/vollstaendig.py" "$f/$teil" "$s" "$n" haiku sonnet opus || { rc=1; break; }
done
[ "$art" = serie ] || [ $rc -ne 0 ] || vorspann || { rc=1; echo "another text before the question than in trials 63 B and 69: find it before the series (L#125)" >&2; }
echo "Ende $(date '+%F %H:%M'), Exit $rc; nachher: fehlt" >> "$out/verbrauch-$art.txt"
echo "NOW read /usage again and put it into $out/verbrauch-$art.txt (nachher)"
exit $rc
