#!/usr/bin/env python3
"""Ein Flow mit Agentenschritt ohne Modell und ohne Kosten (L#105): vorgegebene Antworten statt eines Modells.

  tools/ersatzmodell.py <antworten.json> <flow> <hülle> <konfiguration> <workspace> [name=wert …]

Kopiert den Workspace in ein Verzeichnis für diesen Lauf (ohne .git), startet auf diesem Rechner einen Dienst, der wie
Ollama antwortet, und lässt den Flow in der Kopie laufen: `ase plan`, dann `ase run` mit dem Hash dieses Plans und
`--no-ask`. Die Konfiguration ist die genannte, nur ihr `model` zeigt auf den Dienst. Der Workspace selbst bleibt, wie er ist.
antworten.json ist eine Liste, je Modellaufruf ein Eintrag: ein Objekt ist ein Term, ein Text geht wörtlich als Antwort
hinaus (für Fließtext statt eines Terms).

Es prüft den Flow, nicht das Modell: ob eine richtige Antwort bis zum Ende durchgeht (Verzeichnisse, Programme, Abnahme)
und eine falsche nicht. Beides gehört vor die Frage nach dem Betrag einer Probe. ase: Umgebung ASE, sonst bin/ase hier.
Exit wie `ase run`; 5, wenn der Lauf mit 0 endet, aber mehr oder weniger Aufrufe brauchte als Antworten da sind; 6, wenn es
keinen Plan gibt; 2 bei falschem Aufruf.
"""
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path


def main(argv):
    if len(argv) < 5 or not Path(argv[4]).is_dir() or any("=" not in a for a in argv[5:]):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        antworten, konfig = json.loads(Path(argv[0]).read_text()), json.loads(Path(argv[3]).read_text())
    except (OSError, ValueError) as e:
        print(f"ersatzmodell: {e}", file=sys.stderr)
        return 2
    if not isinstance(antworten, list) or not all(isinstance(a, (dict, str)) for a in antworten) or not isinstance(konfig, dict):
        print("ersatzmodell: antworten.json ist eine Liste von Termen und Texten", file=sys.stderr)
        return 2
    aufrufe = []

    class Dienst(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            self.rfile.read(int(self.headers["Content-Length"]))
            n = len(aufrufe)
            aufrufe.append(self.path)
            a = antworten[n] if n < len(antworten) else {"type": "Done", "summary": "ersatzmodell: keine Antwort mehr vorgegeben"}
            text = a if isinstance(a, str) else json.dumps({"term": a})
            body = json.dumps({"message": {"content": text}, "done_reason": "stop", "prompt_eval_count": 0, "eval_count": 0}).encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *_):
            pass

    dienst = http.server.HTTPServer(("127.0.0.1", 0), Dienst)
    threading.Thread(target=dienst.serve_forever, daemon=True).start()
    ase = os.environ.get("ASE") or str(Path(__file__).resolve().parent.parent / "bin/ase")
    # Links im PATH aufgelöst: bwrap kann sie sonst nicht einhängen (O#66, wie tools/sbt-cloud.sh)
    pfad = os.pathsep.join(dict.fromkeys(os.path.realpath(d) for d in os.environ["PATH"].split(os.pathsep) if os.path.isdir(d)))
    umgebung = {**os.environ, "PATH": pfad}
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        shutil.copytree(argv[4], t / "ws", symlinks=True, ignore=shutil.ignore_patterns(".git"))
        (t / "runner.json").write_text(json.dumps({**konfig, "model": {"provider": "ollama", "model": "ersatzmodell", "endpoint": f"http://127.0.0.1:{dienst.server_port}"}}))
        gleich = ["--envelope", os.path.abspath(argv[2]), "--config", str(t / "runner.json"), "--workspace", str(t / "ws")]
        plan = subprocess.run([ase, "plan", "--flow", os.path.abspath(argv[1]), *argv[5:], *gleich, "--out", str(t / "plan.json")], env=umgebung, cwd=t / "ws", capture_output=True, text=True)
        gefunden = re.search(r"^hash +([0-9a-f]{64})$", plan.stdout, re.M)
        if plan.returncode or not gefunden:
            print(plan.stdout + plan.stderr + f"ersatzmodell: kein Plan (Exit {plan.returncode})")
            return 6
        lauf = subprocess.run([ase, "run", "--plan", str(t / "plan.json"), *gleich, "--approve", gefunden[1], "--no-ask", "--record", str(t / "record.log")],
                              env=umgebung, cwd=t / "ws", capture_output=True, text=True)
        print(lauf.stdout + lauf.stderr, end="")
        rc = lauf.returncode
    dienst.shutdown()
    print(f"ersatzmodell: {len(aufrufe)} Aufrufe, {len(antworten)} Antworten vorgegeben, ase run Exit {rc}")
    return 5 if rc == 0 and len(aufrufe) != len(antworten) else rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
