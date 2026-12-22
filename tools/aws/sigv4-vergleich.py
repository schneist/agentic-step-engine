#!/usr/bin/env python3
"""Vergleichswerte für SigV4Suite (D#117): die Signatur von botocore, der Bibliothek der aws-CLI, zu festen Anfragen.

    PYTHONPATH=$AWSCLI_DIR python3 tools/aws/sigv4-vergleich.py

Druckt je Fall Name und Kopfzeile Authorization. Der Schlüssel ist das Beispiel aus der AWS-Dokumentation, kein echter
Zugang; es geht nichts ins Netz. Exit 0.
"""
import datetime

try:
    from awscli.botocore import auth, awsrequest, credentials
except ImportError:
    from botocore import auth, awsrequest, credentials

JETZT = datetime.datetime(2026, 12, 22, 7, 30, 0)
KEY, SECRET = "AKIDEXAMPLE", "wJalrXUtnFEMI/K7MDENG+bPxRfiCYEXAMPLEKEY"
FAELLE = [
    ("doppelpunkt-mit-token", "us-east-1", "amazon.nova-pro-v1%3A0", "TOKEN/mit+zeichen==", '{"text":"Gebot für 5 €"}'),
    ("ohne-token", "us-east-2", "moonshotai.kimi-k2.5", None, "{}"),
]


class Uhr(datetime.datetime):
    @classmethod
    def utcnow(cls):
        return JETZT

    @classmethod
    def now(cls, tz=None):
        return JETZT.replace(tzinfo=tz)


for modul in (auth, getattr(auth, "compat", None)):
    if modul is not None and hasattr(modul, "datetime"):
        modul.datetime = Uhr if modul.datetime is datetime.datetime else type("m", (), {"datetime": Uhr, "timezone": datetime.timezone})
if hasattr(auth, "get_current_datetime"):
    auth.get_current_datetime = lambda remove_tzinfo=True: JETZT

for name, region, modell, token, text in FAELLE:
    r = awsrequest.AWSRequest(method="POST", url=f"https://bedrock-runtime.{region}.amazonaws.com/model/{modell}/converse",
                              data=text.encode(), headers={"content-type": "application/json"})
    auth.SigV4Auth(credentials.Credentials(KEY, SECRET, token), "bedrock", region).add_auth(r)
    assert r.headers["X-Amz-Date"] == "20261222T073000Z", r.headers["X-Amz-Date"]
    print(name, r.headers["Authorization"])
