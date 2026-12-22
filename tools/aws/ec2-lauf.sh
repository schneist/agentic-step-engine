#!/usr/bin/env bash
# Startet, beobachtet und beendet eine EC2-Maschine für auction (O#71) mit der Rolle ducktest-ase-ec2 (Profil
# ducktest-ec2 aus ec2-pruefen.sh). Die Maschine führt tools/aws/ec2-maschine.sh aus.
#   ec2-lauf.sh start   NAME REGION ZONE TYP MINUTEN EINGABE.tgz   Spot, nur mit ASE_KOSTEN (L#29)
#   ec2-lauf.sh stand   NAME REGION                                 Zustand der Maschine, Dateien in S3, Ende des Logs
#   ec2-lauf.sh holen   NAME ZIEL                                   aus/NAME/ nach ZIEL
#   ec2-lauf.sh beenden NAME REGION                                 beendet die Maschinen mit Lauf=NAME
# Sperren beim Start: keine zweite Maschine mit demselben NAME (wie A3 in ducktest); Platz im Spot-Kontingent der
# Standard-Familie nach Abzug von ducktest und 16 vCPU Reserve (knowledge/o71/ec2-einrichten.md) bzw. im G-Kontingent.
# Image: Amazon Deep Learning Base (Ubuntu 24.04, SSM-Parameter von AWS); Platte 120 GB gp3, mit der Maschine gelöscht.
# Exit 0 ok; 1 abgelehnt oder gescheitert; 2 Aufruf.
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd)
if command -v aws > /dev/null; then AWS=aws
elif [ -n "${AWSCLI_DIR:-}" ] && [ -d "$AWSCLI_DIR/awscli" ]; then AWS="env PYTHONPATH=$AWSCLI_DIR python3 -m awscli"
else echo "FEHLT: aws-CLI (AWSCLI_DIR)" >&2; exit 1; fi
P="$AWS --profile ducktest-ec2"; S3R=eu-central-1
maske() { sed 's/[0-9]\{12\}/<konto>/g'; }
konto() { $P --region "$S3R" sts get-caller-identity --query Account --output text; }
art=${1:-}; shift || true
case "$art" in
start)
  [ $# -eq 6 ] || { echo "usage: $0 start NAME REGION ZONE TYP MINUTEN EINGABE.tgz" >&2; exit 2; }
  NAME=$1 R=$2 Z=$3 TYP=$4 MIN=$5 EIN=$6
  [ -n "${ASE_KOSTEN:-}" ] || { echo "ASE_KOSTEN fehlt: der Betrag, der dem Nutzer vorher genannt wurde (L#29)" >&2; exit 2; }
  [[ $NAME =~ ^[a-z0-9-]+$ ]] && [[ $MIN =~ ^[0-9]+$ ]] && [ "$MIN" -ge 10 ] && [ "$MIN" -le 2880 ] && [ -f "$EIN" ] \
    || { echo "NAME [a-z0-9-], MINUTEN 10 bis 2880, EINGABE eine Datei" >&2; exit 2; }
  case "$TYP" in g6.xlarge|g6e.xlarge) n=4 q=L-3819A6DF;; c7a.4xlarge|m7a.4xlarge) n=16 q=L-34B43A08;; c7a.8xlarge) n=32 q=L-34B43A08;;
    *) echo "Typ $TYP ist in S-ec2.sh nicht erlaubt" >&2; exit 2;; esac
  K=$(konto) || { echo "Rolle ducktest-ase-ec2 nicht angenommen (ec2-pruefen.sh)" >&2; exit 1; }; B=ducktest-cfd-$K
  da=$($P --region "$R" ec2 describe-instances --filters Name=tag:Lauf,Values="$NAME" Name=instance-state-name,Values=pending,running,stopping,stopped \
       --query 'length(Reservations[].Instances[])' --output text) || exit 1
  [ "$da" = 0 ] || { echo "Maschine für $NAME läuft schon ($da): nichts gestartet" >&2; exit 1; }
  # L#97: Prüfung des Kontingents und Start unter einer Sperre je Region; sie hält, bis die neue Maschine in
  # describe-instances erscheint, damit ein zweiter Start sie mitzählt
  exec 9> "${EC2_SPERRE_DIR:-$HOME}/.ase-ec2-$R.lock"; flock 9
  kont=$($P --region "$R" service-quotas get-service-quota --service-code ec2 --quota-code $q --query Quota.Value --output text) || exit 1
  bel=$($P --region "$R" ec2 describe-instances --filters Name=instance-state-name,Values=pending,running \
        --query 'Reservations[].Instances[?InstanceLifecycle==`spot`].[InstanceType]' --output text) || exit 1
  frei=$(python3 - "$kont" "$q" "$bel" <<'PY'
import re, sys
kont, q, bel = float(sys.argv[1]), sys.argv[2], sys.argv[3].split()
def vcpu(t):
    if t in ("g6.xlarge", "g6e.xlarge"): return 4
    m = re.search(r"(\d*)xlarge", t); return 4 * (int(m.group(1)) if m and m.group(1) else 1) if m else 2
g = [t for t in bel if t.startswith(("g", "vt"))]; s = [t for t in bel if not t.startswith(("g", "vt", "p", "inf", "trn", "f", "x"))]
used = sum(vcpu(t) for t in (g if q == "L-3819A6DF" else s))
print(int(kont - used - (0 if q == "L-3819A6DF" else 16)))
PY
) || exit 1
  [ "$frei" -ge "$n" ] || { echo "Kontingent $q in $R: frei $frei vCPU, gebraucht $n (Reserve für ducktest 16): nichts gestartet" >&2; exit 1; }
  ami=$($P --region "$R" ssm get-parameter --name /aws/service/deeplearning/ami/x86_64/base-oss-nvidia-driver-gpu-ubuntu-24.04/latest/ami-id \
        --query Parameter.Value --output text) || exit 1
  sg=$($P --region "$R" ec2 describe-security-groups --filters Name=group-name,Values=auction-llm --query 'SecurityGroups[0].GroupId' --output text) || exit 1
  [[ $sg == sg-* ]] || { echo "Sicherheitsgruppe auction-llm fehlt in $R (S-ec2.sh)" >&2; exit 1; }
  $P --region "$S3R" s3 cp --only-show-errors "$EIN" "s3://$B/auction-ec2/ein/$NAME/eingabe.tgz" || { echo "Eingabe nicht hochgeladen" >&2; exit 1; }
  ud=$(mktemp); sed -e "s/__NAME__/$NAME/g" -e "s/__BUCKET__/$B/g" -e "s/__MINUTEN__/$MIN/g" "$here/ec2-maschine.sh" > "$ud"
  id=$($P --region "$R" ec2 run-instances --image-id "$ami" --instance-type "$TYP" --placement AvailabilityZone="$Z" \
       --security-group-ids "$sg" --iam-instance-profile Name=ducktest-ase-ec2-instanz \
       --instance-market-options 'MarketType=spot,SpotOptions={SpotInstanceType=one-time,InstanceInterruptionBehavior=terminate}' \
       --instance-initiated-shutdown-behavior terminate \
       --block-device-mappings 'DeviceName=/dev/sda1,Ebs={VolumeSize=120,VolumeType=gp3,DeleteOnTermination=true}' \
       --user-data "file://$ud" \
       --tag-specifications "ResourceType=instance,Tags=[{Key=Projekt,Value=auction},{Key=Lauf,Value=$NAME},{Key=Name,Value=auction-$NAME}]" \
                            "ResourceType=volume,Tags=[{Key=Projekt,Value=auction},{Key=Lauf,Value=$NAME}]" \
       --query 'Instances[0].InstanceId' --output text 2>&1); rc=$?; rm -f "$ud"
  [ $rc = 0 ] || { echo "Start abgelehnt: $(echo "$id" | maske | tail -1)" >&2; exit 1; }
  for _ in $(seq 30); do
    [ "$($P --region "$R" ec2 describe-instances --instance-ids "$id" --query 'length(Reservations[].Instances[])' --output text 2> /dev/null)" = 1 ] && break
    sleep 2; done
  echo "gestartet $id $TYP $Z, Höchstzeit $MIN min, $(date -u +%FT%TZ), Kosten: $ASE_KOSTEN";;
stand)
  [ $# -eq 2 ] || { echo "usage: $0 stand NAME REGION" >&2; exit 2; }
  K=$(konto) || exit 1
  $P --region "$2" ec2 describe-instances --filters Name=tag:Lauf,Values="$1" \
     --query 'Reservations[].Instances[].[InstanceId,InstanceType,State.Name,LaunchTime]' --output text | maske
  $P --region "$S3R" s3 ls --recursive "s3://ducktest-cfd-$K/auction-ec2/aus/$1/" | awk '{n++} /result.json/{r++} /fertig.txt/{f=1} END{print n+0, "Dateien,", r+0, "result.json,", (f?"fertig":"nicht fertig")}'
  t=$(mktemp); $P --region "$S3R" s3 cp --only-show-errors "s3://ducktest-cfd-$K/auction-ec2/aus/$1/lauf.txt" "$t" 2> /dev/null && tail -5 "$t"; rm -f "$t";;
holen)
  [ $# -eq 2 ] || { echo "usage: $0 holen NAME ZIEL" >&2; exit 2; }
  K=$(konto) || exit 1
  $P --region "$S3R" s3 cp --recursive --only-show-errors "s3://ducktest-cfd-$K/auction-ec2/aus/$1/" "$2/" && echo "nach $2: $(find "$2" -name result.json | wc -l) result.json";;
beenden)
  [ $# -eq 2 ] || { echo "usage: $0 beenden NAME REGION" >&2; exit 2; }
  ids=$($P --region "$2" ec2 describe-instances --filters Name=tag:Lauf,Values="$1" Name=tag:Projekt,Values=auction \
        Name=instance-state-name,Values=pending,running,stopping,stopped --query 'Reservations[].Instances[].InstanceId' --output text) || exit 1
  [ -n "$ids" ] || { echo "keine Maschine für $1"; exit 0; }
  # shellcheck disable=SC2086
  $P --region "$2" ec2 terminate-instances --instance-ids $ids --query 'TerminatingInstances[].[InstanceId,CurrentState.Name]' --output text;;
*) echo "usage: $0 start|stand|holen|beenden …" >&2; exit 2;;
esac
