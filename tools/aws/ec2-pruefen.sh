#!/usr/bin/env bash
# Prüft in der Cloud-Sitzung, ob der Block S-ec2 wirkt, mit dem Schlüssel von ducktest-ase selbst, und druckt die
# Spot- und On-Demand-Lage für g6.xlarge und g6e.xlarge, billigste Stelle zuerst (wie spotpreise.json in ducktest,
# über mehrere Regionen), dazu die CPU-Typen (llama.cpp nur auf dem Prozessor, wie auf Harrysole) und je Region, wie
# viel vCPU Spot schon belegt ist: von ducktest (alles ohne Tag Projekt=auction) und von auction. ducktest teilt sich das
# Kontingent der Standard-Familie je Region mit uns; frei für auction ist Kontingent − belegt − 16 vCPU Reserve für
# ducktest (eine Maschine; Nutzer 21.12.: „Reserve auf 16 senken“). Legt das Profil ducktest-ec2 an (Rolle ducktest-ase-ec2, Quelle ducktest-ase).
#   tools/aws/ec2-pruefen.sh [REGIONEN]      Vorgabe wie in S-ec2.sh
# Es entstehen keine Kosten: gestartet wird nur mit --dry-run (AWS prüft die Rechte und startet nichts).
# Der Schlüssel kommt aus DUCKTEST_ASE_KEY_ID und DUCKTEST_ASE_SECRET; er wird nur nach ~/.aws/credentials geschrieben
# (Modus 600), nie ins Repository. Kontonummern werden als <konto> gedruckt.
# Exit 0, wenn jede Probe das Erwartete zeigt; 1 sonst; 2 Aufruf.
set -uo pipefail
REGIONEN=${1:-eu-central-1,eu-west-1,eu-north-1,us-east-1,us-east-2,us-west-2}
if command -v aws > /dev/null; then AWS=aws
elif [ -n "${AWSCLI_DIR:-}" ] && [ -d "$AWSCLI_DIR/awscli" ]; then AWS="env PYTHONPATH=$AWSCLI_DIR python3 -m awscli"
else echo "FEHLT: aws-CLI (installieren oder AWSCLI_DIR setzen)" >&2; exit 1; fi
[ -n "${DUCKTEST_ASE_KEY_ID:-}" ] && [ -n "${DUCKTEST_ASE_SECRET:-}" ] || { echo "FEHLT: DUCKTEST_ASE_KEY_ID/SECRET in der Umgebung" >&2; exit 1; }
maske() { sed 's/[0-9]\{12\}/<konto>/g'; }
mkdir -p ~/.aws && chmod 700 ~/.aws; umask 077
python3 - <<'PY'
import configparser, os
home = os.path.expanduser("~/.aws"); c = configparser.ConfigParser(); c.read(f"{home}/credentials")
c["ducktest-ase"] = {"aws_access_key_id": os.environ["DUCKTEST_ASE_KEY_ID"], "aws_secret_access_key": os.environ["DUCKTEST_ASE_SECRET"]}
with open(f"{home}/credentials", "w") as f: c.write(f)
PY
fehler=0; R1=${REGIONEN%%,*}
ich=$($AWS --profile ducktest-ase --region "$R1" sts get-caller-identity --query Arn --output text 2>&1) || true
case "$ich" in *:user/ducktest-ase) echo "ok   Schlüssel gehört zu ducktest-ase";; *) echo "FEHLT Schlüssel: $ich" | maske; exit 1;; esac
K=$(echo "$ich" | cut -d: -f5)
python3 - "$K" <<'PY'
import configparser, os, sys
p = os.path.expanduser("~/.aws/config"); c = configparser.ConfigParser(); c.read(p)
c["profile ducktest-ec2"] = {"role_arn": f"arn:aws:iam::{sys.argv[1]}:role/ducktest-ase-ec2", "source_profile": "ducktest-ase"}
with open(p, "w") as f: c.write(f)
PY
P="$AWS --profile ducktest-ec2"
rolle=$($P --region "$R1" sts get-caller-identity --query Arn --output text 2>&1) || true
case "$rolle" in *assumed-role/ducktest-ase-ec2/*) echo "ok   Rolle ducktest-ase-ec2 angenommen";; *) echo "FEHLT Rolle: $rolle" | maske; exit 1;; esac

# Spot-Preise der letzten Stunde je Region und Zone, On-Demand zum Vergleich steht in der AWS-Preisliste (nicht hier)
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
start=$(date -u -d '-1 hour' +%Y-%m-%dT%H:%M:%SZ)
for R in ${REGIONEN//,/ }; do
  $P --region "$R" ec2 describe-spot-price-history --instance-types g6.xlarge g6e.xlarge c7a.4xlarge m7a.4xlarge c7a.8xlarge --product-descriptions Linux/UNIX \
     --start-time "$start" --query 'SpotPriceHistory[].[InstanceType,AvailabilityZone,SpotPrice,Timestamp]' --output text \
     > "$T/spot-$R.txt" 2> "$T/spot-$R.err" || { echo "FEHLT Spot-Preise $R: $(maske < "$T/spot-$R.err" | tail -1)"; fehler=1; }
  $P --region "$R" ec2 describe-instances --filters Name=instance-state-name,Values=pending,running \
     --query 'Reservations[].Instances[].[InstanceType,InstanceLifecycle,Tags[?Key==`Projekt`]|[0].Value]' --output text \
     | sed "s/^/$R /" >> "$T/belegt.txt" 2>> "$T/belegt.err" || { echo "FEHLT Instanzen lesen $R"; fehler=1; }
  for q in L-DB2E81BA L-3819A6DF L-34B43A08; do
    v=$($P --region "$R" service-quotas get-service-quota --service-code ec2 --quota-code $q --query Quota.Value --output text 2>&1) || v="?"
    echo "$R $q $v" >> "$T/kontingent.txt"
  done
done
python3 - "$T" <<'PY'
import glob, sys, collections, re
t = sys.argv[1]; neu = {}
for f in glob.glob(f"{t}/spot-*.txt"):
    for z in open(f):
        typ, zone, preis, zeit = z.split()
        if (typ, zone) not in neu or zeit > neu[(typ, zone)][1]:
            neu[(typ, zone)] = (float(preis), zeit)
kont = collections.defaultdict(dict)
for z in open(f"{t}/kontingent.txt"):
    r, q, v = z.split(maxsplit=2); kont[r][q] = v.strip()
VCPU = {"g6.xlarge": 4, "g6e.xlarge": 4, "c7a.4xlarge": 16, "m7a.4xlarge": 16, "c7a.8xlarge": 32}
belegt = collections.defaultdict(lambda: [0, 0])   # Region: [ducktest und andere, auction], nur Spot
import os
if os.path.exists(f"{t}/belegt.txt"):
    for z in open(f"{t}/belegt.txt"):
        f = z.split()
        if len(f) < 3 or f[2] != "spot":
            continue
        n = VCPU.get(f[1])
        if n is None:
            n = int(re.search(r"(\d+)xlarge", f[1]).group(1)) * 4 if re.search(r"(\d+)xlarge", f[1]) else 4
        belegt[f[0]][1 if len(f) > 3 and f[3] == "auction" else 0] += n
for typ in ("g6.xlarge", "g6e.xlarge"):
    print(f"Spot {typ}, USD je Stunde, billigste zuerst (Kontingent G-Spot / G-On-Demand der Region in vCPU):")
    for (t2, zone), (p, zeit) in sorted(neu.items(), key=lambda x: x[1][0]):
        if t2 == typ:
            r = zone[:-1]
            print(f"  {p:.4f}  {zone:16} {kont[r].get('L-3819A6DF', '?'):>6} / {kont[r].get('L-DB2E81BA', '?'):<6} {zeit}")
for typ in ("c7a.4xlarge", "m7a.4xlarge", "c7a.8xlarge"):
    print(f"Spot {typ} ({VCPU[typ]} vCPU), USD je Stunde, billigste zuerst (Standard-Spot: Kontingent, belegt ducktest/auction, frei für auction):")
    for (t2, zone), (p, zeit) in sorted(neu.items(), key=lambda x: x[1][0]):
        if t2 == typ:
            r = zone[:-1]
            try:
                frei = int(float(kont[r].get("L-34B43A08", "0")) - sum(belegt[r]) - 16)
            except ValueError:
                frei = "?"
            print(f"  {p:.4f}  {zone:16} {kont[r].get('L-34B43A08', '?'):>6}  {belegt[r][0]:>3}/{belegt[r][1]:<3} {frei!s:>4}  {zeit}")
PY

# Starten nur im Trockenlauf: erlaubt (DryRunOperation) mit Typ und Tag; abgelehnt (UnauthorizedOperation) sonst
ami=$($P --region "$R1" ssm get-parameter --name /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64 \
      --query Parameter.Value --output text 2>&1) || { echo "FEHLT Image lesen: $ami" | maske; exit 1; }
echo "ok   Image lesen ($R1)"
sg=$($P --region "$R1" ec2 describe-security-groups --filters Name=group-name,Values=auction-llm --query 'SecurityGroups[0].GroupId' --output text 2>&1)
case "$sg" in sg-*) echo "ok   Sicherheitsgruppe auction-llm in $R1";; *) echo "FEHLT Sicherheitsgruppe in $R1: $sg" | maske; fehler=1;; esac
probe() { # erwartet name typ tag
  local tags=(); [ "$4" = mit ] && tags=(--tag-specifications 'ResourceType=instance,Tags=[{Key=Projekt,Value=auction}]')
  local a; a=$($P --region "$R1" ec2 run-instances --dry-run --image-id "$ami" --instance-type "$3" --security-group-ids "$sg" \
      --instance-market-options MarketType=spot "${tags[@]}" 2>&1)
  case "$a" in *"$1"*) echo "ok   $2";; *) echo "FEHLER $2: $(echo "$a" | maske | tail -1)"; fehler=1;; esac
}
probe DryRunOperation "Spot g6.xlarge mit Tag: erlaubt (Trockenlauf)" g6.xlarge mit
probe DryRunOperation "Spot m7a.4xlarge mit Tag: erlaubt (Trockenlauf)" m7a.4xlarge mit
probe UnauthorizedOperation "p5.48xlarge: abgelehnt" p5.48xlarge mit
probe UnauthorizedOperation "g6.xlarge ohne Tag: abgelehnt" g6.xlarge ohne
# Gegenprobe: ducktest-ase selbst darf nicht starten (Lesen darf es schon aus ducktest, Block S-ase: DescribeInstances)
a=$($AWS --profile ducktest-ase --region "$R1" ec2 run-instances --dry-run --image-id "$ami" --instance-type g6.xlarge \
    --security-group-ids "$sg" --tag-specifications 'ResourceType=instance,Tags=[{Key=Projekt,Value=auction}]' 2>&1)
case "$a" in *UnauthorizedOperation*) echo "ok   ducktest-ase ohne Rolle: darf nicht starten";;
  *) echo "FEHLER ducktest-ase ohne Rolle: $(echo "$a" | maske | tail -1)"; fehler=1;; esac
exit $fehler
