#!/usr/bin/env bash
# Probe für ec2-maschine.sh und ec2-lauf.sh ohne AWS: eine aws-CLI als Ersatz, die S3 auf einen Ordner abbildet und
# run-instances mitschreibt. Erwartet: die Maschine holt die Eingabe, ruft start.sh, lädt AUS mit fertig.txt hoch und
# schaltet ab (Höchstzeit und am Ende); ec2-lauf.sh start setzt Platzhalter, Tags, Spot, Beenden beim Abschalten und
# lehnt ohne ASE_KOSTEN, bei einer laufenden Maschine desselben Namens und bei vollem Kontingent ab.
# Exit 0, wenn alles so ist; 1 sonst.
set -u
here=$(cd "$(dirname "$0")" && pwd); t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
fehler=0; pruef() { if eval "$2"; then echo "ok   $1"; else echo "FEHLER $1"; fehler=1; fi; }
mkdir -p "$t/bin" "$t/s3"
cat > "$t/bin/aws" <<'E'
#!/usr/bin/env bash
echo "$*" >> "$T/calls.txt"
a="$*"
case "$a" in
  *"sts get-caller-identity"*) echo 111122223333;;
  *"describe-instances"*"tag:Lauf"*) echo "${DA:-0}";;
  *"describe-instances"*"--instance-ids"*) echo 1;;
  *"describe-instances"*) echo "${BELEGT:-c7a.4xlarge} $(cat "$T/laufend" 2> /dev/null)";;
  *"get-service-quota"*) echo "${KONT:-96.0}";;
  *"ssm get-parameter"*) echo ami-123;;
  *"describe-security-groups"*) echo sg-1;;
  *"run-instances"*) for x in "$@"; do case "$x" in file://*) cp "${x#file://}" "$T/userdata.sh";; esac; done
     sleep "${STARTDAUER:-0}"; [ -n "${MERKEN:-}" ] && printf '%s ' m7a.4xlarge >> "$T/laufend"; echo i-0abc;;
  *"s3 cp"*) src= dst=; for x in "$@"; do case "$x" in s3://*|/*) if [ -z "$src" ]; then src=$x; else dst=$x; fi;; esac; done
     src=${src/s3:\/\//$T/s3/}; dst=${dst/s3:\/\//$T/s3/}
     if [[ $a == *--recursive* ]]; then mkdir -p "$dst" && cp -r "$src/." "$dst"; else mkdir -p "$(dirname "$dst")" && cp "$src" "$dst"; fi;;
esac
E
chmod +x "$t/bin/aws"; export T=$t PATH=$t/bin:$PATH

# Maschine: Eingabe mit start.sh, das eine Datei nach AUS schreibt
mkdir -p "$t/e" && printf '#!/usr/bin/env bash\necho hallo > "$2/ergebnis.txt"; exit 0\n' > "$t/e/start.sh" && tar -czf "$t/e.tgz" -C "$t/e" .
mkdir -p "$t/s3/bkt/auction-ec2/ein/lauf1" && cp "$t/e.tgz" "$t/s3/bkt/auction-ec2/ein/lauf1/eingabe.tgz"
sed -e s/__NAME__/lauf1/g -e s/__BUCKET__/bkt/g -e s/__MINUTEN__/90/g "$here/ec2-maschine.sh" > "$t/ud.sh"
WURZEL=$t/w ABSCHALTEN="echo ABSCHALTEN" bash "$t/ud.sh"; rc=$?
pruef "Maschine Exit 0" '[ $rc = 0 ]'
pruef "Ergebnis und fertig.txt (0) in S3 aus/lauf1" '[ -f "$t/s3/bkt/auction-ec2/aus/lauf1/ergebnis.txt" ] && [ "$(cat "$t/s3/bkt/auction-ec2/aus/lauf1/fertig.txt")" = 0 ]'
pruef "Höchstzeit 90 min (auch in S3) und Abschalten am Ende" 'grep -q "ABSCHALTEN -h +90" "$t/s3/bkt/auction-ec2/aus/lauf1/maschine.log" && grep -q "ABSCHALTEN -h now" "$t/w/aus/maschine.log"'
rm -rf "$t/s3/bkt/auction-ec2/ein/lauf1"; WURZEL=$t/w2 ABSCHALTEN="echo ABSCHALTEN" bash "$t/ud.sh"; rc=$?
pruef "ohne Eingabe: Exit 10, fertig.txt 10 hochgeladen" '[ $rc = 10 ] && [ "$(cat "$t/s3/bkt/auction-ec2/aus/lauf1/fertig.txt")" = 10 ]'

# Steuerskript
L=$here/ec2-lauf.sh
bash "$L" start lauf2 eu-north-1 eu-north-1c m7a.4xlarge 600 "$t/e.tgz" > /dev/null 2>&1; pruef "ohne ASE_KOSTEN: abgelehnt (Exit 2)" '[ $? = 2 ]'
ASE_KOSTEN=test bash "$L" start lauf2 eu-north-1 eu-north-1c m7a.4xlarge 600 "$t/e.tgz" > "$t/start.txt" 2>&1; rc=$?
pruef "Start: Exit 0, Instanz genannt" '[ $rc = 0 ] && grep -q "gestartet i-0abc m7a.4xlarge" "$t/start.txt"'
pruef "Eingabe in S3 ein/lauf2" '[ -f "$t/s3/ducktest-cfd-111122223333/auction-ec2/ein/lauf2/eingabe.tgz" ]'
pruef "Startskript mit Name, Bucket und 600 min" 'grep -q "^NAME=lauf2; B=ducktest-cfd-111122223333; MIN=600;" "$t/userdata.sh"'
pruef "Spot, Beenden beim Abschalten, Tags Projekt/Lauf, Zone, Instanzrolle" \
  'r=$(grep run-instances "$t/calls.txt"); [[ $r == *MarketType=spot* && $r == *"--instance-initiated-shutdown-behavior terminate"* && $r == *Key=Projekt,Value=auction* && $r == *Key=Lauf,Value=lauf2* && $r == *AvailabilityZone=eu-north-1c* && $r == *ducktest-ase-ec2-instanz* ]]'
DA=1 ASE_KOSTEN=test bash "$L" start lauf2 eu-north-1 eu-north-1c m7a.4xlarge 600 "$t/e.tgz" > /dev/null 2>&1; pruef "zweite Maschine desselben Namens: abgelehnt" '[ $? = 1 ]'
BELEGT="c7a.4xlarge c7a.4xlarge c7a.4xlarge c7a.4xlarge" ASE_KOSTEN=test bash "$L" start lauf3 eu-north-1 eu-north-1c m7a.4xlarge 600 "$t/e.tgz" > /dev/null 2>&1
pruef "Kontingent: 96 − 64 belegt − 16 Reserve = 16 frei, m7a passt" '[ $? = 0 ]'
BELEGT="c7a.4xlarge c7a.4xlarge c7a.4xlarge c7a.4xlarge c7a.4xlarge" ASE_KOSTEN=test bash "$L" start lauf4 eu-north-1 eu-north-1c m7a.4xlarge 600 "$t/e.tgz" > /dev/null 2>&1
pruef "Kontingent: 0 frei, abgelehnt" '[ $? = 1 ]'
ASE_KOSTEN=test bash "$L" start lauf5 eu-north-1 eu-north-1c p5.48xlarge 600 "$t/e.tgz" > /dev/null 2>&1; pruef "fremder Typ: abgelehnt (Exit 2)" '[ $? = 2 ]'
# L#97: zwei Starts zugleich, Platz nur für einen (96 − 64 − 16 = 16): mit der Sperre startet genau einer
rm -f "$t/laufend"; export EC2_SPERRE_DIR=$t
for n in p1 p2; do ( MERKEN=1 STARTDAUER=1 BELEGT="c7a.4xlarge c7a.4xlarge c7a.4xlarge c7a.4xlarge" ASE_KOSTEN=test bash "$L" start $n eu-north-1 eu-north-1c m7a.4xlarge 600 "$t/e.tgz" > "$t/par-$n.txt" 2>&1 ) & done; wait
pruef "zwei Starts zugleich: genau einer gestartet" '[ "$(cat "$t"/par-p?.txt | grep -c '^gestartet')" = 1 ]'
exit $fehler
