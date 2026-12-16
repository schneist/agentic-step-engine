#!/usr/bin/env bash
# Prüft in der Cloud-Sitzung, ob der Block S-bedrock wirkt, mit dem Schlüssel von ducktest-ase selbst (Wirkung prüfen,
# nicht nur Ausführung; ducktest ANFRAGE_LEHREN_CLOUD.md). Legt das Profil ducktest-bedrock an (Rolle
# ducktest-ase-bedrock, Quelle ducktest-ase), wie einrichten.sh in ducktest das Profil ducktest-start.
#   tools/aws/bedrock-pruefen.sh [REGION] [--aufruf MODELL-ID]
# Ohne --aufruf entstehen keine Kosten. Mit --aufruf ein Aufruf mit höchstens 5 Ausgabe-Tokens an das genannte Modell
# (bei Claude Haiku 5.5 weit unter 0.001 USD), nur nach dem „ja“ des Nutzers.
# Der Schlüssel kommt aus DUCKTEST_ASE_KEY_ID und DUCKTEST_ASE_SECRET der Umgebung; er wird nur nach ~/.aws/credentials
# geschrieben (Modus 600), nie ins Repository. Exit 0, wenn jede Probe das Erwartete zeigt; 1 sonst; 2 Aufruf.
set -uo pipefail
R=${1:-us-east-1}; MODELL=""
[ "${2:-}" = "--aufruf" ] && { MODELL=${3:-}; [ -n "$MODELL" ] || { echo "Aufruf: $0 [REGION] [--aufruf MODELL-ID]" >&2; exit 2; }; }
# aws-CLI: die installierte, sonst eine entpackte unter AWSCLI_DIR (Quelle: awscli.amazonaws.com, wie einrichten.sh in ducktest)
if command -v aws > /dev/null; then AWS=aws
elif [ -n "${AWSCLI_DIR:-}" ] && [ -f "$AWSCLI_DIR/bin/aws" ]; then AWS="env PYTHONPATH=$AWSCLI_DIR python3 $AWSCLI_DIR/bin/aws"
else echo "FEHLT: aws-CLI (installieren oder AWSCLI_DIR setzen)" >&2; exit 1; fi
[ -n "${DUCKTEST_ASE_KEY_ID:-}" ] && [ -n "${DUCKTEST_ASE_SECRET:-}" ] || { echo "FEHLT: DUCKTEST_ASE_KEY_ID/SECRET in der Umgebung" >&2; exit 1; }
mkdir -p ~/.aws && chmod 700 ~/.aws
umask 077
python3 - "$R" <<'PY'
import configparser, os, sys
r = sys.argv[1]; home = os.path.expanduser("~/.aws")
c = configparser.ConfigParser(); c.read(f"{home}/credentials")
c["ducktest-ase"] = {"aws_access_key_id": os.environ["DUCKTEST_ASE_KEY_ID"], "aws_secret_access_key": os.environ["DUCKTEST_ASE_SECRET"]}
with open(f"{home}/credentials", "w") as f: c.write(f)
PY
fehler=0
ich=$($AWS --profile ducktest-ase --region "$R" sts get-caller-identity --query Arn --output text 2>&1) || true
case "$ich" in *:user/ducktest-ase) echo "ok   Schlüssel gehört zu ducktest-ase";; *) echo "FEHLT Schlüssel: $ich" | sed 's/[0-9]\{12\}/<konto>/g'; exit 1;; esac
K=$(echo "$ich" | cut -d: -f5)
python3 - "$R" "$K" <<'PY'
import configparser, os, sys
r, k = sys.argv[1:3]; p = os.path.expanduser("~/.aws/config")
c = configparser.ConfigParser(); c.read(p)
c["profile ducktest-bedrock"] = {"role_arn": f"arn:aws:iam::{k}:role/ducktest-ase-bedrock", "source_profile": "ducktest-ase", "region": r}
with open(p, "w") as f: c.write(f)
PY
rolle=$($AWS --profile ducktest-bedrock sts get-caller-identity --query Arn --output text 2>&1) || true
case "$rolle" in *assumed-role/ducktest-ase-bedrock/*) echo "ok   Rolle ducktest-ase-bedrock angenommen";; *) echo "FEHLT Rolle: $rolle" | sed 's/[0-9]\{12\}/<konto>/g'; exit 1;; esac
n=$($AWS --profile ducktest-bedrock bedrock list-foundation-models --by-output-modality TEXT --query 'length(modelSummaries)' --output text 2>&1) || true
case "$n" in ''|*[!0-9]*) echo "FEHLT Modelle lesen: $n" | sed 's/[0-9]\{12\}/<konto>/g'; fehler=1;; *) echo "ok   Modelle lesen: $n mit Textausgabe in $R";; esac
# Gegenproben: was die Rolle nicht darf, und dass ducktest-ase ohne Rolle nicht aufrufen darf
if $AWS --profile ducktest-bedrock s3api list-buckets > /dev/null 2>&1; then echo "FEHLER Rolle darf S3 auflisten"; fehler=1; else echo "ok   Rolle darf S3 nicht auflisten"; fi
if $AWS --profile ducktest-ase --region "$R" bedrock list-foundation-models > /dev/null 2>&1; then echo "FEHLER ducktest-ase darf Bedrock ohne Rolle"; fehler=1; else echo "ok   ducktest-ase ohne Rolle: kein Bedrock"; fi
if [ -n "$MODELL" ]; then
  a=$($AWS --profile ducktest-bedrock bedrock-runtime converse --model-id "$MODELL" \
      --messages '[{"role":"user","content":[{"text":"Reply with OK."}]}]' --inference-config '{"maxTokens":5}' \
      --query '[output.message.content[0].text,usage.inputTokens,usage.outputTokens]' --output text 2>&1) || true
  case "$a" in *OK*|*Ok*|*ok*) echo "ok   Aufruf $MODELL: $a";; *) echo "FEHLT Aufruf $MODELL: $a" | sed 's/[0-9]\{12\}/<konto>/g'; fehler=1;; esac
fi
exit $fehler
