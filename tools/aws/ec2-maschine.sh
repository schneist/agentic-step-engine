#!/usr/bin/env bash
# Startskript (user-data) einer EC2-Maschine für auction (O#71), eingesetzt von tools/aws/ec2-lauf.sh, das die Platzhalter
# __NAME__, __BUCKET__ und __MINUTEN__ ersetzt. Die Maschine hat keinen Zugang von außen; sie
#   1. setzt eine feste Höchstzeit (shutdown nach __MINUTEN__ Minuten; die Maschine ist mit Beenden beim Abschalten
#      gestartet, also verschwindet sie dann samt Platte),
#   2. holt s3://__BUCKET__/auction-ec2/ein/__NAME__/eingabe.tgz und entpackt es,
#   3. ruft dessen start.sh EINGABE AUS auf,
#   4. lädt AUS alle 5 Minuten und am Ende nach s3://__BUCKET__/auction-ec2/aus/__NAME__/ (ein Spot-Einzug verliert
#      höchstens 5 Minuten; ein neuer Start mit den bisherigen Ergebnissen in der Eingabe fragt nur, was fehlt),
#   5. schreibt fertig.txt mit dem Exit von start.sh und schaltet sich ab.
# Die Instanzrolle darf nur ein/ lesen und aus/ schreiben (S-ec2.sh). WURZEL und ABSCHALTEN nur für Tests.
set -u
NAME=__NAME__; B=__BUCKET__; MIN=__MINUTEN__; W=${WURZEL:-/opt/auction}; AUS_S3=s3://$B/auction-ec2/aus/$NAME
ABSCHALTEN=${ABSCHALTEN:-shutdown}; export HOME=${HOME:-/root} AWS_DEFAULT_REGION=${S3_REGION:-eu-central-1}
mkdir -p "$W/aus"; exec > "$W/aus/maschine.log" 2>&1
echo "START $(date -Is) $NAME, Höchstzeit $MIN min"
$ABSCHALTEN -h "+$MIN" || echo "Höchstzeit nicht gesetzt"
hochladen() { aws s3 cp --recursive --only-show-errors "$W/aus" "$AUS_S3/" || echo "$(date -Is) Hochladen gescheitert"; }
ende() { echo "ENDE $(date -Is) Exit $1"; echo "$1" > "$W/aus/fertig.txt"; hochladen; $ABSCHALTEN -h now; exit "$1"; }
aws s3 cp --only-show-errors "s3://$B/auction-ec2/ein/$NAME/eingabe.tgz" "$W/eingabe.tgz" || ende 10
mkdir -p "$W/ein" && tar -xzf "$W/eingabe.tgz" -C "$W/ein" || ende 11
[ -f "$W/ein/start.sh" ] || ende 12
( while sleep 300; do hochladen; done ) & sync_pid=$!
bash "$W/ein/start.sh" "$W/ein" "$W/aus"; rc=$?
kill "$sync_pid" 2> /dev/null
ende "$rc"
