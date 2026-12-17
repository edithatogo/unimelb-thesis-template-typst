"""Exercise export integrity with synthetic bytes, never native PDF qualification."""
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts import export_latex_receipt as exporter

ROOT = Path(__file__).resolve().parents[2]
CANONICAL = ROOT / "contracts/thesis/v1"


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value) + "\n", encoding="utf-8")


def git(root, *arguments):
    return subprocess.run(["git", "-C", str(root), *arguments], check=True,
                          capture_output=True, text=True, timeout=15).stdout.strip()


class LatexReceiptExportTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / ".gitignore").write_text("engines/latex/build/\n", encoding="utf-8")
        for name in exporter.provenance_manifest.SOURCE_FILES:
            destination = self.root / "engines/latex" / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "engines/latex" / name, destination)
        git(self.root, "init", "-q")
        git(self.root, "add", ".")
        git(self.root, "-c", "user.name=Synthetic Fixture", "-c", "user.email=fixture@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "-q", "-m", "Synthetic source fixture")
        self.source = exporter.source_snapshot(self.root)
        self.output = exporter.output_root(self.root)
        self.started = datetime.now(timezone.utc) - timedelta(seconds=5)
        self.reports = {}
        for report_role, pdf_role, label in (
            ("verification", "pdf", "final"),
            ("first_replay_report", "first_replay_pdf", "first"),
            ("second_replay_report", "second_replay_pdf", "second"),
        ):
            data = ("%PDF-synthetic-test-only-" + label + "\n").encode()
            path = self.output / exporter.NATIVE[pdf_role]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            report = {"schema_version": 1, "status": "passed", "pdf_sha256": hashlib.sha256(data).hexdigest(),
                      "pdf_bytes": len(data), "page_count": 2, "normalized_text_sha256": "a" * 64,
                      "embedded_font_count": 18, "source_date_epoch": "1735689600"}
            if label == "first":
                report["replay"] = {"status": "passed", "comparison": "normalized text and page count", "pdf_bytes_equal": False}
            self.reports[report_role] = report
        final = self.reports["verification"]
        self.reports["provenance"] = {
            "schema_version": 1, "status": "evidence-only", "scope": "same-run-validated-synthetic-PDF",
            "source_binding": "fresh-verified-clean-checkout",
            "source": {"revision": self.source["revision"], "tracked_dirty": False},
            "sources": {name: exporter.evidence.digest(self.root / "engines/latex" / name)
                        for name in exporter.provenance_manifest.SOURCE_FILES},
            "pdf": {"sha256": final["pdf_sha256"], "bytes": final["pdf_bytes"], "page_count": final["page_count"],
                    "normalized_text_sha256": final["normalized_text_sha256"]},
            "source_date_epoch": final["source_date_epoch"],
            "font_inventory": {"count": 18, "sha256": "d" * 64},
            "tool_versions": {tool: "synthetic fixture version" for tool in exporter.provenance_manifest.VERSION_TOOLS},
            "cross_environment_reproducible": False, "institutional_acceptance": False,
            "accessibility_conformance": "unverified", "human_review": "not-assessed",
        }
        fixtures = json.loads((CANONICAL / "fixtures.json").read_text())["fixtures"]
        cases = []
        for fixture in fixtures:
            oracle = json.loads((CANONICAL / fixture["path"]).read_text())["expected"]
            row = {"id": fixture["id"], "sha256": fixture["sha256"]}
            if oracle["result"] == "invalid":
                row.update(normalization="expected-invalid", rendering="not-applicable", error_code=oracle["error_code"])
            else:
                row.update(normalization="executed-pass", rendering="unexecuted", diagnostic_codes=sorted(oracle["diagnostic_codes"]))
            cases.append(row)
        chosen = next(row for row in cases if row["id"] == "doctoral-monograph")
        self.reports["contract"] = {
            "schema_version": 1, "status": "passed", "scope": "latex-metadata-only-qualification-slice",
            "latex_revision": self.source["revision"], "upstream_revision": exporter.contract_consumer.UPSTREAM_REVISION,
            "contract_sha256": exporter.contract_consumer.MANIFEST_SHA256,
            "fixture_manifest_sha256": exporter.contract_consumer.FIXTURES_SHA256,
            "contract_version": "1.0.0", "adapter_version": "1.0.0", "contract_status": "candidate-schema-api",
            "input_cases": cases, "rendered_fixture": chosen["id"], "rendered_fixture_sha256": chosen["sha256"],
            "rendered_scope": deepcopy(exporter.RENDERED_SCOPE), "not_qualified": deepcopy(exporter.NOT_QUALIFIED),
            "rendered": {"rendering": "executed-pass", "title_page": 1, "abstract_page": 2,
                         "metadata_fields": 5, "physical_pages": 4, "pdf_bytes": 123, "pdf_sha256": "b" * 64},
            "institutional_approval": "unverified", "pdf_accessibility": "unverified",
            "publication_rights": "unverified", "full_contract_acceptance": "unexecuted",
        }
        self.reports["accessibility"] = {
            "schema_version": 1, "status": "tagging-unqualified", "pdf_a_qualified": False, "pdf_ua_qualified": False,
            "requires_human_accessibility_review": True, "requires_machine_validator": True,
        }
        self.reports["rights"] = {"scope": "rights-preflight-only", "status": "plan-only", "release_authorized": False,
                                  "requires_output_scan": True, "human_permission_review": "not-assessed", "contract_version": "1.0.0"}
        for role, report in self.reports.items():
            write_json(self.output / exporter.NATIVE[role], report)
        coverage = self.output / "coverage/coverage.xml"
        coverage.parent.mkdir(parents=True)
        coverage.write_text("<coverage />\n", encoding="utf-8")
        (self.output / "verification/Thesis.log").write_text("Synthetic native log\n", encoding="utf-8")
        # The native consumer's pinned checkout validation is separately tested
        # by the preserved engine. Read the actual pinned canonical fixture bytes
        # here while keeping this test independent of a network checkout.
        patcher = patch.object(exporter.contract_consumer, "pinned_inputs", return_value=(CANONICAL, ROOT / "scripts/thesis_contract.py"))
        self.addCleanup(patcher.stop)
        patcher.start()

    def produce(self, **changes):
        arguments = {"source_root": self.root, "upstream": self.root / "pinned-upstream",
                     "started_at": self.started.isoformat()}
        arguments.update(changes)
        return exporter.produce(**arguments)

    def save(self, role):
        write_json(self.output / exporter.NATIVE[role], self.reports[role])

    def reject(self, code, **changes):
        with self.assertRaises(exporter.evidence.ReceiptError) as caught:
            self.produce(**changes)
        self.assertEqual(caught.exception.code, code)
        wrapper = json.loads((self.output / exporter.WRAPPER).read_text())
        self.assertEqual(wrapper["result"], "fail")
        self.assertFalse((self.output / exporter.SIDECAR).exists())

    def test_schema_valid_partial_receipt_binds_available_bytes_and_uncollected_specimen(self):
        original = {path.relative_to(self.output).as_posix(): path.read_bytes()
                    for path in self.output.rglob("*") if path.is_file()}
        wrapper, sidecar = self.produce()
        exporter.evidence.schema_check(exporter.evidence.load_profile()["central"], wrapper)
        self.assertEqual(wrapper["result"], "partial")
        self.assertEqual(sidecar["source"], self.source)
        self.assertEqual(len(sidecar["normalization_cases"]), 18)
        self.assertEqual(sum(row["normalization"] == "expected-invalid" for row in sidecar["normalization_cases"]), 9)
        self.assertFalse(sidecar["rendered_specimen"]["contract_pdf_retained"])
        self.assertEqual(sidecar["rendered_specimen"]["pdf_retention"], "uncollected")
        self.assertEqual([check["result"] for check in wrapper["checks"]], ["pass"] * 6 + ["skip"] * 7)
        self.assertEqual({row["path"] for row in sidecar["artifacts"]}, set(original))
        for item in wrapper["artifacts"]:
            self.assertEqual(exporter.evidence.digest(self.output / item["path"]), item["sha256"])
        for name, data in original.items():
            self.assertEqual((self.output / name).read_bytes(), data)
        self.assertFalse(json.loads((self.output / "replay-evidence/first-report.json").read_text())["replay"]["pdf_bytes_equal"])

    def test_reexport_invalidates_previous_receipt_when_pdf_bytes_change(self):
        self.produce()
        (self.output / exporter.NATIVE["first_replay_pdf"]).write_bytes(b"%PDF-tampered\n")
        self.reject("native-pdf-mismatch")

    def test_missing_replay_member_cannot_be_exported(self):
        (self.output / exporter.NATIVE["second_replay_report"]).unlink()
        self.reject("missing-artifact")

    def test_replay_comparison_cannot_disguise_different_normalized_output(self):
        self.reports["second_replay_report"]["normalized_text_sha256"] = "c" * 64
        self.save("second_replay_report")
        self.reject("replay-mismatch")

    def test_binary_replay_equality_is_not_invented(self):
        self.reports["first_replay_report"]["replay"]["pdf_bytes_equal"] = True
        self.save("first_replay_report")
        self.reject("replay-mismatch")

    def test_missing_duplicate_or_false_case_inventory_is_rejected(self):
        original = deepcopy(self.reports["contract"])
        for mutate in (
            lambda rows: rows.pop(),
            lambda rows: rows.__setitem__(0, deepcopy(rows[1])),
            lambda rows: rows[0].update(error_code="wrong-oracle"),
            lambda rows: rows[0].update(sha256="f" * 64),
        ):
            with self.subTest(mutation=mutate):
                self.reports["contract"] = deepcopy(original)
                mutate(self.reports["contract"]["input_cases"])
                self.save("contract")
                self.reject("contract-mismatch")

    def test_other_commit_cannot_relabel_old_native_reports(self):
        git(self.root, "-c", "user.name=Synthetic Fixture", "-c", "user.email=fixture@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "--allow-empty", "-q", "-m", "New commit with same source tree")
        self.reject("provenance-mismatch")

    def test_dirty_source_or_changed_native_source_digest_is_rejected(self):
        source = self.root / "engines/latex/template/Thesis.cls"
        source.write_text(source.read_text() + "\n% synthetic change\n", encoding="utf-8")
        self.reject("dirty-source")
        git(self.root, "restore", "--", "engines/latex/template/Thesis.cls")
        self.reports["provenance"]["sources"]["template/Thesis.cls"] = "f" * 64
        self.save("provenance")
        self.reject("source-digest-mismatch")

    def test_unsupported_approval_claims_are_rejected(self):
        for role, field, value in (("rights", "release_authorized", True),
                                    ("accessibility", "pdf_ua_qualified", True),
                                    ("contract", "full_contract_acceptance", "passed")):
            with self.subTest(role=role):
                previous = self.reports[role][field]
                self.reports[role][field] = value
                self.save(role)
                self.reject("contract-mismatch" if role == "contract" else "qualification-promotion")
                self.reports[role][field] = previous
                self.save(role)

    def test_linked_or_duplicate_key_artifacts_are_rejected(self):
        path = self.output / exporter.NATIVE["rights"]
        original = path.read_bytes()
        path.unlink()
        path.symlink_to(self.output / exporter.NATIVE["accessibility"])
        self.reject("unsafe-path")
        path.unlink()
        path.write_bytes(original[:-2] + b',"status":"plan-only"}\n')
        self.reject("invalid-json")

    def test_artifacts_before_native_start_are_stale(self):
        self.started = datetime.now(timezone.utc) + timedelta(minutes=1)
        self.reject("stale-artifact")

    def test_artifact_count_limit_rejects_inventory_before_reading(self):
        with patch.object(exporter, "MAX_ARTIFACTS", 12), patch.object(exporter, "read_artifact") as reader:
            self.reject("artifact-limit")
        reader.assert_not_called()

    def test_file_size_limit_rejects_before_opening_artifact(self):
        path = self.output / exporter.NATIVE["pdf"]
        with patch.object(Path, "open", side_effect=AssertionError("oversized file must not be opened")):
            with self.assertRaises(exporter.evidence.ReceiptError) as caught:
                exporter.read_artifact(path, path.stat().st_size - 1)
        self.assertEqual(caught.exception.code, "artifact-limit")
        # Extra uploaded JSON must obey the same limit as the named reports.
        limit = max(path.stat().st_size for path in self.output.rglob("*.json")) + 1
        extra = self.output / "verification/extra.json"
        extra.write_text(json.dumps({"synthetic_padding": "x" * limit}), encoding="utf-8")
        with patch.object(exporter, "MAX_JSON_BYTES", limit):
            with self.assertRaises(exporter.evidence.ReceiptError) as caught:
                exporter.collect(self.output, self.started)
        self.assertEqual(caught.exception.code, "artifact-limit")

    def test_total_size_limit_rejects_accumulation_at_the_boundary(self):
        moment = datetime.now(timezone.utc)
        _, sidecar = self.produce(now=moment)
        total = sum(item["bytes"] for item in sidecar["artifacts"]) + len(exporter.json_bytes(sidecar))
        with patch.object(exporter, "MAX_TOTAL_BYTES", total):
            self.produce(now=moment)
        with patch.object(exporter, "MAX_TOTAL_BYTES", total - 1):
            self.reject("artifact-limit", now=moment)

    def test_workflow_exports_after_native_stages_and_uploads_both_documents(self):
        workflow = (ROOT / ".github/workflows/thesis-engines.yml").read_text()
        self.assertLess(workflow.index("latex_evidence_started_at="), workflow.index("make coverage PYTHON=python"))
        invocation = "python ../../scripts/export_latex_receipt.py --upstream build/contract-upstream --started-at"
        self.assertGreater(workflow.index(invocation), workflow.index("python -m scripts.rights_projection"))
        for name in (exporter.WRAPPER, exporter.SIDECAR):
            self.assertIn("            engines/latex/build/" + name + "\n", workflow)


if __name__ == "__main__":
    unittest.main()
