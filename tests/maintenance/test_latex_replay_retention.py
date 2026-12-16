"""Retain the actual LaTeX replay pair across a later fresh provenance build."""

import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import textwrap
import unittest
from unittest.mock import patch

from engines.latex.scripts import verify as latex_verify


ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github/workflows/thesis-engines.yml"


def preservation_commands():
    """Exercise the receiving workflow's actual commands without native TeX."""
    workflow = WORKFLOW.read_text(encoding="utf-8")
    native_run = workflow.split("          run: |\n", 1)[1]
    shell_options = textwrap.dedent(native_run.split(
        "            export DEBIAN_FRONTEND=noninteractive\n", 1,
    )[0])
    after_replay = workflow.split("            make replay PYTHON=python\n", 1)[1]
    commands = textwrap.dedent(after_replay.split(
        "            python -m scripts.verify_science\n", 1,
    )[0])
    if not commands.strip():
        raise AssertionError("No replay preservation before the next native stage")
    return shell_options + commands


class LatexReplayRetentionTests(unittest.TestCase):
    def setUp(self):
        self.work = tempfile.TemporaryDirectory()
        self.addCleanup(self.work.cleanup)
        self.root = Path(self.work.name)
        self.saved = self.root / "build/replay-evidence"
        self.expected = {}
        for directory, name in (("verification", "first"), ("replay", "second")):
            source = self.root / "build" / directory
            source.mkdir(parents=True)
            # Deliberately distinct bytes: semantic repeatability must not be
            # silently promoted to binary reproducibility by preservation.
            pdf = f"Synthetic {name} output; not a real PDF\n".encode()
            report = {
                "schema_version": 1, "status": "passed", "page_count": 2,
                "normalized_text_sha256": "a" * 64,
                "pdf_sha256": hashlib.sha256(pdf).hexdigest(),
                "pdf_bytes": len(pdf),
            }
            if name == "first":
                report["replay"] = {
                    "status": "passed", "comparison": "normalized text and page count",
                    "pdf_bytes_equal": False,
                }
            raw = (json.dumps(report, indent=2) + "\n").encode()
            (source / "report.json").write_bytes(raw)
            (source / "Thesis.pdf").write_bytes(pdf)
            self.expected[f"{name}-report.json"] = raw
            self.expected[f"{name}.pdf"] = pdf

    def preserve(self):
        return subprocess.run(
            ["bash", "-c", preservation_commands()],
            cwd=self.root, capture_output=True, text=True, timeout=10, check=False,
        )

    def test_actual_workflow_retains_pair_after_native_verifier_resets_outputs(self):
        result = self.preserve()
        self.assertEqual(result.returncode, 0, result.stderr)

        def fresh_build(_root, evidence, _environment):
            report = {"schema_version": 1, "status": "passed"}
            (evidence / "Thesis.pdf").write_bytes(b"Later provenance build\n")
            latex_verify.write_report(evidence, report)
            return report

        # Provenance invokes this exact verifier with replay=False. Its cleanup
        # must still clear both working directories, without erasing the pair.
        with patch.object(latex_verify, "build_once", side_effect=fresh_build):
            latex_verify.verify(self.root)
        self.assertEqual(list((self.root / "build/replay").iterdir()), [])
        current = json.loads((self.root / "build/verification/report.json").read_text())
        self.assertNotIn("replay", current)
        for name, original in self.expected.items():
            with self.subTest(name=name):
                self.assertEqual((self.saved / name).read_bytes(), original)
        for name in ("first", "second"):
            report = json.loads((self.saved / f"{name}-report.json").read_text())
            pdf = (self.saved / f"{name}.pdf").read_bytes()
            self.assertEqual(report["pdf_sha256"], hashlib.sha256(pdf).hexdigest())
            self.assertEqual(report["pdf_bytes"], len(pdf))
        first = json.loads((self.saved / "first-report.json").read_text())
        self.assertIs(first["replay"]["pdf_bytes_equal"], False)

    def test_missing_member_cannot_complete_preservation(self):
        (self.root / "build/replay/report.json").unlink()
        result = self.preserve()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.saved / "second-report.json").exists())

    def test_preexisting_snapshot_is_not_silently_reused_or_overwritten(self):
        self.saved.mkdir()
        sentinel = self.saved / "first-report.json"
        sentinel.write_bytes(b"Existing attempt\n")
        result = self.preserve()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(sentinel.read_bytes(), b"Existing attempt\n")

    def test_retained_pair_is_in_the_existing_artifact_before_provenance_reset(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        self.assertLess(workflow.index("make replay PYTHON=python"),
                        workflow.index("mkdir build/replay-evidence"))
        self.assertLess(workflow.index("mkdir build/replay-evidence"),
                        workflow.index("python -m scripts.provenance_manifest"))
        artifact = workflow.split("          name: consolidated-latex-evidence\n", 1)[1]
        artifact_paths = artifact.split("          if-no-files-found:", 1)[0]
        self.assertIn("            engines/latex/build/replay-evidence/\n", artifact_paths)


if __name__ == "__main__":
    unittest.main()
