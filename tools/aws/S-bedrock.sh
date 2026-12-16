#!/usr/bin/env bash
# S-bedrock: Rolle für Modellaufrufe in Amazon Bedrock aus der ase-Sitzung (O#71, Versuche für Paper 1).
# Nach dem Muster von S-start in ducktest (ase/README.md): eine Rolle, die nur der Benutzer ducktest-ase annehmen darf;
# ducktest-ase selbst bekommt kein neues Recht und keinen neuen Schlüssel.
#
# In der AWS CloudShell als Administrator ausführen; darf beliebig oft laufen (ersetzt nur Vertrauen und Richtlinie):
#   bash S-bedrock.sh [REGION] [BUDGET_USD] [E-MAIL]
# REGION      Region der Aufrufe, Vorgabe us-east-1 (dort die meisten Modelle); eu-central-1 für Daten in der EU.
# BUDGET_USD  optional: monatliches AWS-Budget „auction-bedrock“ mit Mail bei 50, 90 und 100 % (zweites Netz; das erste
#             ist der Kostenwächter der Serie, der beim genannten Betrag anhält). Ohne E-MAIL kein Budget.
#
# Die Rolle darf: Modelle und Inferenzprofile lesen, Modelle aufrufen (InvokeModel, Converse, auch über
# regionsübergreifende Profile). Sie darf nicht: Modelle anpassen oder bereitstellen, Stapelaufträge, Protokollierung,
# Guardrails, irgendetwas außerhalb von Bedrock. Erwartet am Ende: „Lesen Aufrufen“ und die Simulation mit
# allowed / implicitDeny wie angegeben, dann „>>> BLOCK S-bedrock OK“.
set -euo pipefail
R=${1:-us-east-1}; BUDGET=${2:-}; MAIL=${3:-}
K=$(aws sts get-caller-identity --query Account --output text)
ROLLE=ducktest-ase-bedrock
aws iam get-user --user-name ducktest-ase --query User.Arn --output text > /dev/null \
  || { echo "Benutzer ducktest-ase fehlt: erst Block S-ase aus ducktest (ase/README.md)"; exit 1; }
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
cat > "$T/vertrauen.json" <<J
{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":{"AWS":"arn:aws:iam::$K:user/ducktest-ase"},"Action":"sts:AssumeRole"}]}
J
cat > "$T/rechte.json" <<J
{"Version":"2012-10-17","Statement":[
 {"Sid":"Lesen","Effect":"Allow","Action":["bedrock:ListFoundationModels","bedrock:GetFoundationModel","bedrock:ListInferenceProfiles","bedrock:GetInferenceProfile"],"Resource":"*"},
 {"Sid":"Aufrufen","Effect":"Allow","Action":["bedrock:InvokeModel","bedrock:InvokeModelWithResponseStream"],"Resource":["arn:aws:bedrock:*::foundation-model/*","arn:aws:bedrock:::foundation-model/*","arn:aws:bedrock:$R:$K:inference-profile/*"]}]}
J
(aws iam create-role --role-name "$ROLLE" --assume-role-policy-document "file://$T/vertrauen.json" --max-session-duration 43200 \
   --tags Key=Projekt,Value=auction Key=Zweck,Value=bedrock-versuche --query Role.Arn --output text 2> /dev/null) \
 || { aws iam update-assume-role-policy --role-name "$ROLLE" --policy-document "file://$T/vertrauen.json" \
      && echo "Rolle $ROLLE gab es schon, Vertrauen erneuert"; }
aws iam put-role-policy --role-name "$ROLLE" --policy-name bedrock-aufrufen --policy-document "file://$T/rechte.json"
aws iam get-role-policy --role-name "$ROLLE" --policy-name bedrock-aufrufen --query 'PolicyDocument.Statement[].Sid' --output text

# Wirkung prüfen, bevor der Schlüssel es tut (ducktest, ANFRAGE_LEHREN_CLOUD.md: ein Block stand im Repo und war nie
# ausgeführt). Erwartet: InvokeModel allowed; CreateModelCustomizationJob, s3:ListBucket, ec2:RunInstances implicitDeny.
A=arn:aws:iam::$K:role/$ROLLE
sleep 10   # IAM braucht nach dem Anlegen einige Sekunden, bis die Simulation die Rolle kennt
aws iam simulate-principal-policy --policy-source-arn "$A" --action-names bedrock:InvokeModel \
  --resource-arns "arn:aws:bedrock:$R::foundation-model/beispiel" --query 'EvaluationResults[].[EvalActionName,EvalDecision]' --output text
aws iam simulate-principal-policy --policy-source-arn "$A" \
  --action-names bedrock:CreateModelCustomizationJob s3:ListBucket ec2:RunInstances \
  --query 'EvaluationResults[].[EvalActionName,EvalDecision]' --output text

if [ -n "$BUDGET" ] && [ -n "$MAIL" ]; then
  cat > "$T/budget.json" <<J
{"BudgetName":"auction-bedrock","BudgetLimit":{"Amount":"$BUDGET","Unit":"USD"},"TimeUnit":"MONTHLY","BudgetType":"COST",
 "CostFilters":{"Service":["Amazon Bedrock"]}}
J
  N='[{"Notification":{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":50,"ThresholdType":"PERCENTAGE"},"Subscribers":[{"SubscriptionType":"EMAIL","Address":"'"$MAIL"'"}]},
      {"Notification":{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":90,"ThresholdType":"PERCENTAGE"},"Subscribers":[{"SubscriptionType":"EMAIL","Address":"'"$MAIL"'"}]},
      {"Notification":{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":100,"ThresholdType":"PERCENTAGE"},"Subscribers":[{"SubscriptionType":"EMAIL","Address":"'"$MAIL"'"}]}]'
  if aws budgets describe-budget --account-id "$K" --budget-name auction-bedrock > /dev/null 2>&1; then
    aws budgets update-budget --account-id "$K" --new-budget "file://$T/budget.json" && echo "Budget auction-bedrock auf $BUDGET USD gesetzt"
  else
    aws budgets create-budget --account-id "$K" --budget "file://$T/budget.json" --notifications-with-subscribers "$N" \
      && echo "Budget auction-bedrock ($BUDGET USD im Monat) angelegt"
  fi
  echo "Hinweis: Modelle anderer Anbieter rechnet AWS teils als Marketplace-Dienst ab; nach der Probe im Cost Explorer"
  echo "         nachsehen, unter welchem Dienst sie stehen, und das Budget bei Bedarf darauf erweitern."
fi

echo "Modelle mit Textausgabe in $R (Kennungen für die Serie):"
aws bedrock list-foundation-models --region "$R" --by-output-modality TEXT \
  --query 'modelSummaries[].[providerName,modelId,inferenceTypesSupported[0]]' --output text | sort | head -200
echo "Freischalten: Modelle anderer Anbieter werden beim ersten Aufruf über den AWS Marketplace abonniert, Anthropic"
echo "verlangt einmal die Angaben zum Anwendungsfall (Bedrock-Konsole, Model access). Beides einmal als Administrator."
echo "Profil in der Sitzung (macht tools/aws/bedrock-pruefen.sh): role_arn = $A, source_profile = ducktest-ase, region = $R"
echo ">>> BLOCK S-bedrock OK"
