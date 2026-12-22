package ase.model

import java.net.URI
import java.nio.charset.StandardCharsets.UTF_8
import java.security.MessageDigest
import java.time.{Instant, ZoneOffset}
import java.time.format.DateTimeFormatter
import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec

/** Zugang zu AWS aus der Umgebung. toString nennt keinen Wert: ein Zugang soll in keiner Meldung stehen. */
final case class AwsCredentials(accessKeyId: String, secretAccessKey: String, sessionToken: Option[String]):
  override def toString: String = "AwsCredentials(…)"

object AwsCredentials:
  val KeyId = "AWS_ACCESS_KEY_ID"
  val Secret = "AWS_SECRET_ACCESS_KEY"
  val Token = "AWS_SESSION_TOKEN"

  /** Left: der Name der ersten Variable, die fehlt oder leer ist. Das Sitzungstoken fehlt bei einem festen Schlüssel. */
  def from(env: Map[String, String]): Either[String, AwsCredentials] =
    def set(k: String): Option[String] = env.get(k).filter(_.nonEmpty)
    for
      id <- set(KeyId).toRight(KeyId)
      secret <- set(Secret).toRight(Secret)
    yield AwsCredentials(id, secret, set(Token))

/** AWS Signature Version 4 für einen POST ohne Query, von Hand über javax.crypto (D#117: kein AWS-SDK). Geprüft gegen
  * botocore (SigV4Suite).
  */
object SigV4:
  private val stamp = DateTimeFormatter.ofPattern("yyyyMMdd'T'HHmmss'Z'").withZone(ZoneOffset.UTC)
  private val algorithm = "AWS4-HMAC-SHA256"

  /** Kopfzeilen für die Anfrage. content-type und host setzt der Transport; beide sind mit unterschrieben, host so, wie
    * java.net.http ihn aus dem URI sendet.
    */
  def headers(
      credentials: AwsCredentials,
      region: String,
      service: String,
      uri: URI,
      contentType: String,
      body: String,
      now: Instant
  ): List[(String, String)] =
    val time = stamp.format(now)
    val day = time.take(8)
    val token = credentials.sessionToken.map("x-amz-security-token" -> _).toList
    // nach Namen sortiert, wie die kanonische Form es verlangt
    val signed = (List("content-type" -> contentType, "host" -> uri.getHost, "x-amz-date" -> time) ++ token).sortBy(_._1)
    val names = signed.map(_._1).mkString(";")
    // Der Pfad des URI ist schon kodiert; die kanonische Form kodiert ihn ein zweites Mal (außer bei S3)
    val path = uri.getRawPath.split("/", -1).map(encode).mkString("/")
    val canonical = (List("POST", path, "") ++ signed.map((k, v) => s"$k:${v.trim}") ++ List("", names, hex(sha256(body)))).mkString("\n")
    val scope = s"$day/$region/$service/aws4_request"
    val toSign = List(algorithm, time, scope, hex(sha256(canonical))).mkString("\n")
    val key = List(day, region, service, "aws4_request").foldLeft(s"AWS4${credentials.secretAccessKey}".getBytes(UTF_8))(hmac)
    val authorization =
      s"$algorithm Credential=${credentials.accessKeyId}/$scope, SignedHeaders=$names, Signature=${hex(hmac(key, toSign))}"
    ("x-amz-date" -> time) :: token ::: List("authorization" -> authorization)

  /** Prozentkodierung nach RFC 3986: nur Buchstaben, Ziffern und - . _ ~ bleiben. */
  def encode(s: String): String =
    s.getBytes(UTF_8).map { b =>
      val c = (b & 0xff).toChar
      if (c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z') || (c >= '0' && c <= '9') || "-._~".contains(c) then c.toString
      else f"%%${b & 0xff}%02X"
    }.mkString

  private def sha256(s: String): Array[Byte] = MessageDigest.getInstance("SHA-256").digest(s.getBytes(UTF_8))

  private def hmac(key: Array[Byte], data: String): Array[Byte] =
    val mac = Mac.getInstance("HmacSHA256")
    mac.init(SecretKeySpec(key, "HmacSHA256"))
    mac.doFinal(data.getBytes(UTF_8))

  private def hex(bytes: Array[Byte]): String = bytes.map(b => f"${b & 0xff}%02x").mkString
