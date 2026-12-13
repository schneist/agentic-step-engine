package ase.runner

import ase.core.Canonical
import cats.effect.IO

import java.io.IOException
import java.nio.file.{FileVisitResult, Files, LinkOption, Path, SimpleFileVisitor}
import java.nio.file.attribute.BasicFileAttributes
import java.security.MessageDigest
import scala.collection.mutable.ListBuffer
import scala.jdk.CollectionConverters.*
import scala.util.Using

/** Tree-Hash eines Verzeichnisses (D#77, D#78): SHA-256 über „sha256  pfad“ je Datei, nach Pfad sortiert, Pfade
  * relativ mit „/“. `.git/` bleibt draußen, leere Verzeichnisse zählen nicht, ein Link geht mit dem SHA-256 seines
  * Ziels als Text ein und wird nicht verfolgt. Erkennt einen Stand am Inhalt, ohne git. Die reine Funktion `of`, das
  * Einsammeln am Rand in `collect`.
  *
  * `exclude` (D#115): relative Pfade aus `workspaceExclude` der Runner-Konfiguration. Ein Verzeichnis darunter wird
  * nicht betreten, eine Datei mit diesem Pfad nicht gelesen; beide gehen nicht in den Hash ein. Ohne Eintrag ist der
  * Hash derselbe wie vorher, und solange keine Datei unter einem ausgeschlossenen Pfad liegt, auch mit.
  */
object TreeHash:
  def of(entries: List[(String, String)]): String =
    Canonical.sha256Hex(entries.sortBy(_._1).map((path, sha) => s"$sha  $path\n").mkString)

  /** Bleibt der relative Pfad (Segmente) außerhalb des Hashs? `.git` überall, sonst ein Eintrag aus exclude, der den
    * Pfad selbst oder ein Verzeichnis darüber nennt.
    */
  def outside(rel: Vector[String], exclude: List[Vector[String]]): Boolean =
    rel.contains(".git") || exclude.exists(e => e.nonEmpty && rel.startsWith(e))

  def collect(dir: Path, exclude: List[Vector[String]] = Nil): IO[String] = IO.blocking {
    val root = dir.toAbsolutePath.normalize
    val entries = ListBuffer.empty[(String, String)]
    def rel(p: Path): Vector[String] = root.relativize(p).iterator.asScala.map(_.toString).toVector
    Files.walkFileTree(
      root,
      new SimpleFileVisitor[Path]:
        override def preVisitDirectory(d: Path, attrs: BasicFileAttributes): FileVisitResult =
          if d != root && outside(rel(d), exclude) then FileVisitResult.SKIP_SUBTREE else FileVisitResult.CONTINUE
        override def visitFile(p: Path, attrs: BasicFileAttributes): FileVisitResult =
          val r = rel(p)
          if !outside(r, exclude) then
            val sha =
              if attrs.isSymbolicLink then Canonical.sha256Hex(Files.readSymbolicLink(p).toString)
              else fileSha(p)
            entries += r.mkString("/") -> sha
          FileVisitResult.CONTINUE
        override def visitFileFailed(p: Path, e: IOException): FileVisitResult = throw e
    )
    of(entries.toList)
  }

  private def fileSha(p: Path): String =
    val md = MessageDigest.getInstance("SHA-256")
    Using.resource(Files.newInputStream(p, LinkOption.NOFOLLOW_LINKS)) { in =>
      val buf = new Array[Byte](1 << 16)
      var n = in.read(buf)
      while n >= 0 do
        md.update(buf, 0, n)
        n = in.read(buf)
    }
    md.digest.map(b => f"${b & 0xff}%02x").mkString
