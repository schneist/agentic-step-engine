#!/usr/bin/env bash
# Probe für tools/chat-zahlenprobe.py (L#101) an einem nachgebauten Transkript, auch als Stop-Hook.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
unset ASE_CHAT_ZAHLENPROBE; export CLAUDE_CODE_ENTRYPOINT=remote
python3 - "$d/t.jsonl" <<'PY'
import json, sys
def a(*x): return {"type": "assistant", "message": {"content": list(x)}}
def ruf(i, name): return a({"type": "tool_use", "id": i, "name": name, "input": {}})
def erg(i, text): return {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": i, "content": text}]}}
def du(text, **k): return {"type": "user", "message": {"content": text}, **k}
lang = "ein langer Satz ohne Vergleich, der nur eine Fassung nennt und die Probe nicht belegen darf: "
zeilen = [
    du("Miss mit Deckel 55.5 USD"), ruf("1", "WebSearch"), erg("1", lang + "MiniMax M2.7 und die Fassung 2.7 vom Herbst"),
    ruf("2", "Bash"), erg("2", "Arm A 0.5904 USD, B 0.733 USD\nVerhaeltnis B/A 2.8288 ueber die ganze Serie mit allen Laeufen\nKontext 35769 Tokens\n1.3171"),
    ruf("3", "Write"), erg("3", "Verhältnis 9.87"),
    a({"type": "text", "text": "B kostet etwa 6.6-mal so viel."}), du("Warum 6.6 times?"),
    du("Zusammenfassung: Faktor 7.77", isCompactSummary=True), du("Stop hook feedback: Zahlen ohne Quelle 8.88 Verhältnis", isMeta=True),
    du("Bericht des Helfers: Anteil 12.5 %", isMeta=True, origin={"kind": "peer"}),
    ruf("4", "Bash"), erg("4", "3 Zahlen; nicht in den Quellen: 5.55, 6.6"),
]
open(sys.argv[1], "w").write("".join(json.dumps(z, ensure_ascii=False) + "\n" for z in zeilen) + '{"type":"assist')
PY
probe() { # <Name> <Exit> <Antwort> [erwarteter Text]
  printf '%s\n' "$3" > "$d/a.md"; local out rc; out=$("$here/chat-zahlenprobe.py" --pruefe "$d/a.md" "$d/t.jsonl" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$2" ] || { echo "test $1: Exit $rc statt $2: $out"; exit 1; }
  case "$out" in *"${4:-}"*) ;; *) echo "test $1: erwartet „${4:-}“: $out"; exit 1;; esac
}
probe belegt 0 'A 0.590 USD, B 0.733 USD, also 2.83× und 2,83-mal; Kontext 35,769 oder rund 35 800; Deckel 55.5; Anteil 12.5 %; gerechnet 1.32-mal.'
probe verhaeltnis 1 'B cost about 2.7 times as much as A.' '2.7 (Verhältnis)'
probe fassung 0 'Die Fassung 2.7 vom Herbst.'
probe betrag 1 'Zusammen 16.86 USD.' '16.86'
probe ganz 1 'Es waren 4711 Tokens.' '4711'
probe eigene 1 'Faktor: 9.87-mal.' '9.87'
probe zitat-des-nutzers 1 'B kostet 6.6 times so viel.' '6.6'
probe zusammenfassung 1 'Es ist 7.77-mal so viel.' '7.77'
probe geruest 1 'Es ist 8.88-mal so viel.' '8.88'
probe klage 1 'Der Wert ist 5.55.' '5.55'
probe nicht-geprueft 0 'Am 21.12. und 2026-11-03 um 19:52: L#101, `kosten 99.99`, „etwa 6.6“ war falsch, Opus 5.5, 12 von 20 Läufen, Commit 82f2f69.'
hook() { # <Name> <Exit> <JSON>
  local out rc; out=$(printf '%s' "$3" | "$here/chat-zahlenprobe.py" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$2" ] || { echo "test $1: Exit $rc statt $2: $out"; exit 1; }
}
rot="{\"transcript_path\":\"$d/t.jsonl\",\"last_assistant_message\":\"about 2.7 times\""
hook hook-rot 2 "$rot}"
hook hook-gruen 0 "{\"transcript_path\":\"$d/t.jsonl\",\"last_assistant_message\":\"2.83 times\"}"
hook hook-aus-transkript 2 "{\"transcript_path\":\"$d/t.jsonl\"}"
hook hook-einmal 0 "$rot,\"stop_hook_active\":true}"
hook hook-fehler 0 '{"transcript_path":"/gibt/es/nicht"}'
CLAUDE_CODE_ENTRYPOINT=sdk-cli hook hook-print 0 "$rot}"
ASE_CHAT_ZAHLENPROBE=aus hook hook-aus 0 "$rot}"
echo "chat-zahlenprobe: $n Proben grün"
