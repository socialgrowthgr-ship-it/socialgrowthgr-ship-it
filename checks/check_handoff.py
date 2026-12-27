"""Reproduce the workshop handoff checks. All materials and decisions are fictional."""
import json
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

CLI = Path(sys.argv[1] if len(sys.argv) > 1 else "sg_artifact_guard.py").resolve()
ACCURATE = "Workshop €40 per person, plus €8 for materials."
MISLEADING = "Workshop €40 per person, materials included."
ORIGINAL = {"caption": ACCURATE, "destination": "example-A", "action": "preview"}
POSTER = "Saturday workshop"


def check(label, approved, edited, poster, mismatch):
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        metadata = root / "metadata.json"
        artwork = root / "poster.txt"

        def run(*args, expected=0):
            proc = subprocess.run([sys.executable, "-I", str(CLI), *args],
                                  cwd=root, capture_output=True, text=True)
            if proc.returncode != expected:
                raise RuntimeError(f"{label}: {proc.returncode} {proc.stderr} {proc.stdout}")
            return json.loads(proc.stderr if expected else proc.stdout)

        metadata.write_text(json.dumps(approved), encoding="utf-8")
        artwork.write_text(POSTER, encoding="utf-8")
        run("freeze", "--root", ".", "--metadata", "metadata.json", "--package",
            "workshop", "--revision", "1", "--out", "manifest.json", "poster.txt")
        args = ["--root", ".", "--manifest", "manifest.json"]
        expiry = datetime.now(timezone.utc) + timedelta(hours=1)
        run("record", *args, "--reviewer", "fictional-reviewer", "--decision",
            "approve", "--expires-at", expiry.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "--out", "receipt.json")
        if edited != approved:
            metadata.write_text(json.dumps(edited), encoding="utf-8")
        if poster != POSTER:
            artwork.write_text(poster, encoding="utf-8")
        result = run("verify", *args, "--receipt", "receipt.json", expected=int(bool(mismatch)))
        if mismatch:
            expected = {"status": "error", "reason": f"artifact differs from manifest: {mismatch}"}
            if result != expected:
                raise AssertionError(result)
        elif result.get("status") != "valid" or result.get("files") != 2:
            raise AssertionError(result)
        print(label, result.get("reason", result["status"]), sep=" | ")


if __name__ == "__main__":
    wrong = dict(ORIGINAL, caption=MISLEADING)
    check("Unchanged", ORIGINAL, ORIGINAL, POSTER, None)
    check("Caption changed", ORIGINAL, wrong, POSTER, "metadata.json")
    check("Destination changed", ORIGINAL, dict(ORIGINAL, destination="example-B"),
          POSTER, "metadata.json")
    check("Poster changed", ORIGINAL, ORIGINAL, "Thursday workshop", "poster.txt")
    check("Misleading at approval, unchanged", wrong, wrong, POSTER, None)
