#!/usr/bin/env bash
# S-ec2: Rolle für GPU-Rechner auf EC2 aus der ase-Sitzung (O#71: Qwen4-35B-A3B und gemma3-27b lokal mit llama.cpp,
# nachdem Harrysole nicht mehr läuft). Nach dem Muster von S-bedrock (tools/aws/S-bedrock.sh) und S-start in ducktest:
# eine Rolle, die nur der Benutzer ducktest-ase annehmen darf; ducktest-ase selbst bekommt kein neues Recht und keinen
# neuen Schlüssel. Wie in ducktest (cfd_49er_v2_uebergabe.md, A3) wird beim Start die billigste Stelle nach Spot-Preis
# gewählt; anders als dort über mehrere Regionen, darum gilt die Rolle in jeder Region der Liste.
#
# In der AWS CloudShell als Administrator ausführen; darf beliebig oft laufen (ersetzt Vertrauen und Richtlinien, legt
# fehlende Sicherheitsgruppen an, sonst nichts):
#   bash S-ec2.sh [REGIONEN] [BUDGET_USD] [E-MAIL]
# REGIONEN    durch Komma getrennt, Vorgabe eu-central-1,eu-west-1,eu-north-1,us-east-1,us-east-2,us-west-2
# BUDGET_USD  optional: monatliches Budget „auction-ec2“ (EC2-Compute) mit Mail bei 50, 90 und 100 %. Ohne E-MAIL keines.
#
# Die Rolle ducktest-ase-ec2 darf:
#   Lesen     Instanzen, Typen, Angebote, Images, Spot-Preise, Netze, Sicherheitsgruppen, Zonen, Kontingente,
#             öffentliche SSM-Parameter von AWS (Kennung des GPU-Images)
#   Starten   nur g6.xlarge (24 GB GPU), g6e.xlarge (48 GB), c7a.4xlarge (16 vCPU, 32 GiB), m7a.4xlarge (16, 64 GiB),
#             c7a.8xlarge (32, 64 GiB), nur mit Tag Projekt=auction, nur in den REGIONEN,
#             nur mit Images von Amazon und der Sicherheitsgruppe auction-llm, Spot oder On-Demand
#   Beenden   nur Instanzen mit Tag Projekt=auction (TerminateInstances)
#   Ablage    s3://ducktest-cfd-<konto>/auction-ec2/ lesen und schreiben
#   PassRole  nur die Instanzrolle ducktest-ase-ec2-instanz an EC2
# Sie darf nicht: andere Typen, ohne Tag, Anhalten/Ändern, Sicherheitsgruppen oder Schlüsselpaare anlegen, IAM sonst,
# anderes in S3. Die Instanzrolle darf nur auction-ec2/ein/ lesen und auction-ec2/aus/ schreiben; kein SSH, kein SSM:
# die Maschine läuft ihr Startskript ab, legt die Ergebnisse in S3 und beendet sich selbst.
# Erwartet am Ende: die Sids, je Region Sicherheitsgruppe und Kontingente, die Simulation wie angegeben,
# dann „>>> BLOCK S-ec2 OK“.
set -euo pipefail
REGIONEN=${1:-eu-central-1,eu-west-1,eu-north-1,us-east-1,us-east-2,us-west-2}; BUDGET=${2:-}; MAIL=${3:-}
K=$(aws sts get-caller-identity --query Account --output text)
ROLLE=ducktest-ase-ec2; INST=ducktest-ase-ec2-instanz; B=ducktest-cfd-$K; SG=auction-llm
aws iam get-user --user-name ducktest-ase --query User.Arn --output text > /dev/null \
  || { echo "Benutzer ducktest-ase fehlt: erst Block S-ase aus ducktest (ase/README.md)"; exit 1; }
aws s3api head-bucket --bucket "$B" 2> /dev/null || { echo "Bucket $B fehlt (ducktest, Block S-ase)"; exit 1; }
RJSON=$(python3 -c 'import json,sys; print(json.dumps(sys.argv[1].split(",")))' "$REGIONEN")
# GPU für schnelle Läufe; CPU wie auf Harrysole (llama.cpp nur auf dem Prozessor), Kontingent der Standard-Familie
TYPEN=g6.xlarge,g6e.xlarge,c7a.4xlarge,m7a.4xlarge,c7a.8xlarge
TJSON=$(python3 -c 'import json,sys; print(json.dumps(sys.argv[1].split(",")))' "$TYPEN")
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT

# 1. Instanzrolle: nur Ein- und Ausgabe unter auction-ec2/
cat > "$T/inst-vertrauen.json" <<J
{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":{"Service":"ec2.amazonaws.com"},"Action":"sts:AssumeRole"}]}
J
cat > "$T/inst-rechte.json" <<J
{"Version":"2012-10-17","Statement":[
 {"Sid":"Ein","Effect":"Allow","Action":"s3:GetObject","Resource":"arn:aws:s3:::$B/auction-ec2/ein/*"},
 {"Sid":"Aus","Effect":"Allow","Action":"s3:PutObject","Resource":"arn:aws:s3:::$B/auction-ec2/aus/*"}]}
J
aws iam create-role --role-name "$INST" --assume-role-policy-document "file://$T/inst-vertrauen.json" \
   --tags Key=Projekt,Value=auction --query Role.Arn --output text 2> /dev/null \
 || aws iam update-assume-role-policy --role-name "$INST" --policy-document "file://$T/inst-vertrauen.json"
aws iam put-role-policy --role-name "$INST" --policy-name ablage --policy-document "file://$T/inst-rechte.json"
aws iam create-instance-profile --instance-profile-name "$INST" > /dev/null 2>&1 || true
aws iam add-role-to-instance-profile --instance-profile-name "$INST" --role-name "$INST" 2> /dev/null || true

# 2. Rolle für die Sitzung
cat > "$T/vertrauen.json" <<J
{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":{"AWS":"arn:aws:iam::$K:user/ducktest-ase"},"Action":"sts:AssumeRole"}]}
J
cat > "$T/rechte.json" <<J
{"Version":"2012-10-17","Statement":[
 {"Sid":"Lesen","Effect":"Allow","Action":["ec2:DescribeInstances","ec2:DescribeInstanceStatus","ec2:DescribeInstanceTypes",
   "ec2:DescribeInstanceTypeOfferings","ec2:DescribeImages","ec2:DescribeSpotPriceHistory","ec2:DescribeSubnets",
   "ec2:DescribeVpcs","ec2:DescribeSecurityGroups","ec2:DescribeAvailabilityZones","ec2:DescribeRegions",
   "ec2:DescribeVolumes","ec2:DescribeSpotInstanceRequests","servicequotas:GetServiceQuota"],"Resource":"*"},
 {"Sid":"Image","Effect":"Allow","Action":["ssm:GetParameter","ssm:GetParameters"],"Resource":"arn:aws:ssm:*::parameter/aws/service/*"},
 {"Sid":"Starten","Effect":"Allow","Action":"ec2:RunInstances","Resource":"arn:aws:ec2:*:$K:instance/*",
   "Condition":{"StringEquals":{"ec2:InstanceType":$TJSON,"aws:RequestTag/Projekt":"auction","aws:RequestedRegion":$RJSON}}},
 {"Sid":"StartenTeile","Effect":"Allow","Action":"ec2:RunInstances","Resource":["arn:aws:ec2:*:$K:volume/*",
   "arn:aws:ec2:*:$K:network-interface/*","arn:aws:ec2:*:$K:subnet/*","arn:aws:ec2:*:$K:spot-instances-request/*"],
   "Condition":{"StringEquals":{"aws:RequestedRegion":$RJSON}}},
 {"Sid":"StartenGruppe","Effect":"Allow","Action":"ec2:RunInstances","Resource":"arn:aws:ec2:*:$K:security-group/*",
   "Condition":{"StringEquals":{"ec2:ResourceTag/Projekt":"auction"}}},
 {"Sid":"StartenImage","Effect":"Allow","Action":"ec2:RunInstances","Resource":"arn:aws:ec2:*::image/*",
   "Condition":{"StringEquals":{"ec2:Owner":"amazon"}}},
 {"Sid":"Taggen","Effect":"Allow","Action":"ec2:CreateTags","Resource":["arn:aws:ec2:*:$K:instance/*","arn:aws:ec2:*:$K:volume/*",
   "arn:aws:ec2:*:$K:network-interface/*","arn:aws:ec2:*:$K:spot-instances-request/*"],
   "Condition":{"StringEquals":{"ec2:CreateAction":"RunInstances"}}},
 {"Sid":"Beenden","Effect":"Allow","Action":["ec2:TerminateInstances","ec2:CancelSpotInstanceRequests"],"Resource":["arn:aws:ec2:*:$K:instance/*","arn:aws:ec2:*:$K:spot-instances-request/*"],
   "Condition":{"StringEquals":{"ec2:ResourceTag/Projekt":"auction"}}},
 {"Sid":"Rolle","Effect":"Allow","Action":"iam:PassRole","Resource":"arn:aws:iam::$K:role/$INST",
   "Condition":{"StringEquals":{"iam:PassedToService":"ec2.amazonaws.com"}}},
 {"Sid":"Ablage","Effect":"Allow","Action":["s3:GetObject","s3:PutObject"],"Resource":"arn:aws:s3:::$B/auction-ec2/*"},
 {"Sid":"AblageListe","Effect":"Allow","Action":"s3:ListBucket","Resource":"arn:aws:s3:::$B",
   "Condition":{"StringLike":{"s3:prefix":"auction-ec2/*"}}}]}
J
(aws iam create-role --role-name "$ROLLE" --assume-role-policy-document "file://$T/vertrauen.json" --max-session-duration 43200 \
   --tags Key=Projekt,Value=auction Key=Zweck,Value=ec2-versuche --query Role.Arn --output text 2> /dev/null) \
 || { aws iam update-assume-role-policy --role-name "$ROLLE" --policy-document "file://$T/vertrauen.json" \
      && echo "Rolle $ROLLE gab es schon, Vertrauen erneuert"; }
aws iam put-role-policy --role-name "$ROLLE" --policy-name ec2-versuche --policy-document "file://$T/rechte.json"
aws iam get-role-policy --role-name "$ROLLE" --policy-name ec2-versuche --query 'PolicyDocument.Statement[].Sid' --output text
# Spot über RunInstances braucht die dienstgebundene Rolle von EC2 Spot einmal im Konto
aws iam create-service-linked-role --aws-service-name spot.amazonaws.com > /dev/null 2>&1 \
  && echo "Dienstrolle für Spot angelegt" || echo "Dienstrolle für Spot gab es schon"

# 3. Je Region: Sicherheitsgruppe ohne eingehende Regeln in der Standard-VPC, Kontingente für G-Instanzen
echo "Region | Sicherheitsgruppe | G On-Demand | G Spot | Standard Spot (vCPU; g6/g6e je 4, c7a/m7a.4xlarge 16, c7a.8xlarge 32)"
for R in ${REGIONEN//,/ }; do
  V=$(aws ec2 describe-vpcs --region "$R" --filters Name=isDefault,Values=true --query 'Vpcs[0].VpcId' --output text 2> /dev/null || echo None)
  if [ "$V" = None ] || [ -z "$V" ]; then echo "$R | keine Standard-VPC: übersprungen | - | -"; continue; fi
  G=$(aws ec2 describe-security-groups --region "$R" --filters Name=vpc-id,Values="$V" Name=group-name,Values=$SG --query 'SecurityGroups[0].GroupId' --output text)
  if [ "$G" = None ]; then
    G=$(aws ec2 create-security-group --region "$R" --vpc-id "$V" --group-name $SG --description "auction llama.cpp, kein Zugang von aussen" \
          --tag-specifications 'ResourceType=security-group,Tags=[{Key=Projekt,Value=auction}]' --query GroupId --output text)
  fi
  q() { aws service-quotas get-service-quota --region "$R" --service-code ec2 --quota-code "$1" --query Quota.Value --output text 2> /dev/null || echo "?"; }
  echo "$R | $G | $(q L-DB2E81BA) | $(q L-3819A6DF) | $(q L-34B43A08)"
done
echo "Ein Kontingent 0 oder kleiner als 4 heißt: in der Konsole (Service Quotas, EC2) für diese Region erhöhen lassen;"
echo "„All G and VT Spot Instance Requests“ für Spot, „Running On-Demand G and VT instances“ für On-Demand."

# 4. Wirkung prüfen, bevor der Schlüssel es tut (ANFRAGE_LEHREN_CLOUD.md in ducktest)
A=arn:aws:iam::$K:role/$ROLLE; R1=${REGIONEN%%,*}
sleep 10
sim() { aws iam simulate-principal-policy --policy-source-arn "$A" --action-names "$1" --resource-arns "$2" \
          --context-entries "${@:3}" --query 'EvaluationResults[0].EvalDecision' --output text; }
falsch=0
pruef() { # erwartet ergebnis text
  echo "erwartet $1: $2  ($3)"; [ "$1" = "$2" ] || falsch=1; }
pruef allowed "$(sim ec2:RunInstances "arn:aws:ec2:$R1:$K:instance/i-beispiel" \
  ContextKeyName=ec2:InstanceType,ContextKeyValues=g6.xlarge,ContextKeyType=string \
  ContextKeyName=aws:RequestTag/Projekt,ContextKeyValues=auction,ContextKeyType=string \
  ContextKeyName=aws:RequestedRegion,ContextKeyValues=$R1,ContextKeyType=string)" "g6.xlarge mit Tag"
pruef allowed "$(sim ec2:RunInstances "arn:aws:ec2:$R1:$K:instance/i-beispiel" \
  ContextKeyName=ec2:InstanceType,ContextKeyValues=m7a.4xlarge,ContextKeyType=string \
  ContextKeyName=aws:RequestTag/Projekt,ContextKeyValues=auction,ContextKeyType=string \
  ContextKeyName=aws:RequestedRegion,ContextKeyValues=$R1,ContextKeyType=string)" "m7a.4xlarge mit Tag"
pruef implicitDeny "$(sim ec2:RunInstances "arn:aws:ec2:$R1:$K:instance/i-beispiel" \
  ContextKeyName=ec2:InstanceType,ContextKeyValues=p5.48xlarge,ContextKeyType=string \
  ContextKeyName=aws:RequestTag/Projekt,ContextKeyValues=auction,ContextKeyType=string \
  ContextKeyName=aws:RequestedRegion,ContextKeyValues=$R1,ContextKeyType=string)" "p5.48xlarge"
pruef implicitDeny "$(sim ec2:RunInstances "arn:aws:ec2:$R1:$K:instance/i-beispiel" \
  ContextKeyName=ec2:InstanceType,ContextKeyValues=g6.xlarge,ContextKeyType=string \
  ContextKeyName=aws:RequestedRegion,ContextKeyValues=$R1,ContextKeyType=string)" "ohne Tag"
pruef implicitDeny "$(sim ec2:TerminateInstances "arn:aws:ec2:$R1:$K:instance/i-beispiel" \
  ContextKeyName=ec2:ResourceTag/Projekt,ContextKeyValues=ducktest,ContextKeyType=string)" "fremde Instanz beenden"
pruef implicitDeny "$(aws iam simulate-principal-policy --policy-source-arn "$A" --action-names ec2:StopInstances \
  --query 'EvaluationResults[0].EvalDecision' --output text)" "anhalten"
[ $falsch = 0 ] || { echo ">>> BLOCK S-ec2 NICHT OK: die Simulation weicht ab (oben); nichts starten, Ausgabe in die Sitzung geben"; exit 1; }

if [ -n "$BUDGET" ] && [ -n "$MAIL" ]; then
  cat > "$T/budget.json" <<J
{"BudgetName":"auction-ec2","BudgetLimit":{"Amount":"$BUDGET","Unit":"USD"},"TimeUnit":"MONTHLY","BudgetType":"COST",
 "CostFilters":{"Service":["Amazon Elastic Compute Cloud - Compute"]}}
J
  N='[{"Notification":{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":50,"ThresholdType":"PERCENTAGE"},"Subscribers":[{"SubscriptionType":"EMAIL","Address":"'"$MAIL"'"}]},
      {"Notification":{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":90,"ThresholdType":"PERCENTAGE"},"Subscribers":[{"SubscriptionType":"EMAIL","Address":"'"$MAIL"'"}]},
      {"Notification":{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":100,"ThresholdType":"PERCENTAGE"},"Subscribers":[{"SubscriptionType":"EMAIL","Address":"'"$MAIL"'"}]}]'
  if aws budgets describe-budget --account-id "$K" --budget-name auction-ec2 > /dev/null 2>&1; then
    aws budgets update-budget --account-id "$K" --new-budget "file://$T/budget.json" && echo "Budget auction-ec2 auf $BUDGET USD gesetzt"
  else
    aws budgets create-budget --account-id "$K" --budget "file://$T/budget.json" --notifications-with-subscribers "$N" \
      && echo "Budget auction-ec2 ($BUDGET USD im Monat) angelegt"
  fi
fi
echo "Profil in der Sitzung (macht tools/aws/ec2-pruefen.sh): role_arn = $A, source_profile = ducktest-ase"
echo ">>> BLOCK S-ec2 OK"
