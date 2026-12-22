package ase.model

import java.net.URI
import java.time.Instant

/** Die Signatur gegen botocore: dieselben Anfragen, Werte aus tools/aws/sigv4-vergleich.py (D#117, L#27). Der Schlüssel
  * ist das Beispiel aus der AWS-Dokumentation.
  */
class SigV4Suite extends munit.FunSuite:
  private val now = Instant.parse("2026-12-22T07:30:00Z")
  private val secret = "wJalrXUtnFEMI/K7MDENG+bPxRfiCYEXAMPLEKEY"

  private def signed(region: String, model: String, token: Option[String], body: String): Map[String, String] =
    val config = ModelConfig.bedrock.copy(model = model, endpoint = s"https://bedrock-runtime.$region.amazonaws.com")
    Bedrock.headers(config, region, AwsCredentials("AKIDEXAMPLE", secret, token), body, now).toMap

  test("Signatur wie botocore: Doppelpunkt im Modell, Sitzungstoken, Umlaute im Text"):
    val h = signed("us-east-1", "amazon.nova-pro-v1:0", Some("TOKEN/mit+zeichen=="), """{"text":"Gebot für 5 €"}""")
    assertEquals(
      h("authorization"),
      "AWS4-HMAC-SHA256 Credential=AKIDEXAMPLE/20261222/us-east-1/bedrock/aws4_request, " +
        "SignedHeaders=content-type;host;x-amz-date;x-amz-security-token, " +
        "Signature=f14fab8105f21b833b36d39788e002de65b15656d6f0efc1605dbdb768d19f96"
    )
    assertEquals(h("x-amz-date"), "20261222T073000Z")
    assertEquals(h("x-amz-security-token"), "TOKEN/mit+zeichen==")

  test("Signatur wie botocore: ohne Sitzungstoken, andere Region"):
    val h = signed("us-east-2", "moonshotai.kimi-k2.5", None, "{}")
    assertEquals(
      h("authorization"),
      "AWS4-HMAC-SHA256 Credential=AKIDEXAMPLE/20261222/us-east-2/bedrock/aws4_request, " +
        "SignedHeaders=content-type;host;x-amz-date, " +
        "Signature=e092c6b1af74fd7617c470357f7e8e3f61f4d8e2ac8b38ae2048ba58fa0c3b86"
    )
    assert(!h.contains("x-amz-security-token"))

  test("Zugang aus der Umgebung: fehlende oder leere Variable beim Namen, kein Wert in toString"):
    val env = Map("AWS_ACCESS_KEY_ID" -> "AKID", "AWS_SECRET_ACCESS_KEY" -> "geheim", "AWS_SESSION_TOKEN" -> "")
    assertEquals(AwsCredentials.from(env), Right(AwsCredentials("AKID", "geheim", None)))
    assertEquals(AwsCredentials.from(env - "AWS_ACCESS_KEY_ID"), Left("AWS_ACCESS_KEY_ID"))
    assertEquals(AwsCredentials.from(env + ("AWS_SECRET_ACCESS_KEY" -> "")), Left("AWS_SECRET_ACCESS_KEY"))
    val shown = AwsCredentials("AKID", "geheim", Some("token")).toString
    assert(List("AKID", "geheim", "token").forall(!shown.contains(_)), shown)
