#!/usr/bin/env python3
"""Lässt a0-freigabe ohne Modell in einer Kopie von HEAD laufen, wie tools/ersatzmodell.py, und beantwortet dazu die Fragen des Flows.

    python3 knowledge/o71/startpruefung-artikel-a/a0_probe.py      druckt je Fall eine Zeile; kein Modell, kein Geld

gut: vollständige Datei. falsch-dann-gut: E3 fehlt, danach eine vollständige Datei. falsch-bleibt: E3 fehlt, danach nur Done.
zweiter-start: Die Datei mit den Entscheidungen liegt schon da. Der Nutzer antwortet überall mit „ja“.
"""
import http.server
import json
import os
import re
import subprocess
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

R = Path(__file__).resolve().parents[3]
P = R / "knowledge/o71/plan-a-flows"
DATEI, PLAN = "knowledge/o71/artikel-a-entscheidungen.md", "knowledge/o71/artikel-a-plan.json"
GUT = "".join(f"{n}: {'entschieden' if n == 'E8' else 'ja'} | folgt dem Vorschlag: ja\n" for n in (f"E{i}" for i in range(1, 10)))
SCHLECHT = GUT.replace("E3: ja | folgt dem Vorschlag: ja\n", "")
FERTIG = {"type": "Done", "summary": "fertig"}


def schreibt(text):
    return {"type": "Seq", "steps": [{"type": "WriteFile", "path": DATEI, "content": text}, FERTIG]}


FAELLE = {"gut": ([schreibt(GUT)], None), "falsch-dann-gut": ([schreibt(SCHLECHT)] + [schreibt(GUT)] * 9, None),
          "falsch-bleibt": ([schreibt(SCHLECHT)] + [FERTIG] * 9, None), "zweiter-start": ([schreibt(GUT)] * 9, GUT)}


def lauf(name):
    antworten, vorher = FAELLE[name]
    aufrufe = []

    class Dienst(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            self.rfile.read(int(self.headers["Content-Length"]))
            term = antworten[len(aufrufe)]
            aufrufe.append(self.path)
            body = json.dumps({"message": {"content": json.dumps({"term": term})}, "done_reason": "stop", "prompt_eval_count": 0, "eval_count": 0}).encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *_):
            pass

    dienst = http.server.HTTPServer(("127.0.0.1", 0), Dienst)
    threading.Thread(target=dienst.serve_forever, daemon=True).start()
    # Links im PATH aufgelöst, sonst scheitert bwrap (O#66)
    env = {**os.environ, "LC_ALL": "C.UTF-8", "PATH": os.pathsep.join(dict.fromkeys(os.path.realpath(d) for d in os.environ["PATH"].split(os.pathsep) if os.path.isdir(d))),
           "JAVA_TOOL_OPTIONS": os.environ.get("JAVA_TOOL_OPTIONS", "") + " -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8"}
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        ws = t / "ws"
        ws.mkdir()
        tar = subprocess.run(["git", "-C", str(R), "archive", "HEAD"], capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", str(ws)], input=tar, check=True)
        if vorher:
            (ws / DATEI).write_text(vorher)
        konfig = json.loads((P / "config-text.json").read_text())
        konfig["model"] = {"provider": "ollama", "model": "ersatzmodell", "endpoint": f"http://127.0.0.1:{dienst.server_port}"}
        (t / "c.json").write_text(json.dumps(konfig))
        gleich = ["--envelope", str(P / "a0-freigabe.envelope.json"), "--config", str(t / "c.json"), "--workspace", str(ws)]

        def ase(*args):
            return subprocess.run([str(R / "bin/ase"), *args], env=env, capture_output=True, text=True)

        plan = ase("plan", "--flow", str(P / "a0-freigabe.flow.json"), *gleich, "--out", str(t / "plan.json"))
        h = re.search(r"^hash +([0-9a-f]{64})$", plan.stdout, re.M)
        assert h, plan.stdout + plan.stderr
        run = ("run", "--plan", str(t / "plan.json"), *gleich, "--approve", h[1], "--no-ask", "--record", str(t / "r.jsonl"))
        r, fragen, aus = ase(*run), 0, ""
        while r.returncode == 2 and fragen < 9:
            r, fragen = ase(*run, "--answer", "ja"), fragen + 1
            aus = r.stdout + r.stderr
        abnahmen = [int(x) for x in re.findall(r"entscheidungen-pruefen\.sh exit (\d)", aus)]
        text = (ws / DATEI).read_text() if (ws / DATEI).exists() else ""
        zellen = [z["zelle"] for z in json.loads((ws / PLAN).read_text())["zellen"]] if (ws / PLAN).exists() else None
    dienst.shutdown()
    return (f"{name}: Exit {r.returncode}; {fragen} Fragen mit „ja“ beantwortet; {len(aufrufe)} Modellaufrufe; Exit der Abnahme {abnahmen}; "
            f"„existiert schon“ {'ja' if 'existiert schon' in aus else 'nein'}; E3 in der Datei {'ja' if 'E3:' in text else 'nein'}; "
            f"artikel-a-plan.json {'nicht geschrieben' if zellen is None else f'geschrieben, {len(zellen)} Zellen, mit Z15 und Z16' if {'Z15', 'Z16'} <= set(zellen) else 'geschrieben, ohne Z15 und Z16'}")


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex:
        for zeile in ex.map(lauf, FAELLE):
            print(zeile, flush=True)
