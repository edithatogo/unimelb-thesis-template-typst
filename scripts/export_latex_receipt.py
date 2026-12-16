#!/usr/bin/env python3
"""Export bounded native LaTeX evidence through the existing central v1 wrapper.

This receiver-owned adapter reads preserved engine outputs without changing the
imported engine. A partial receipt is not full contract or release acceptance.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(ROOT))

from engines.latex.scripts import contract_consumer, provenance_manifest
from scripts import requirement_evidence as evidence

REPOSITORY = "edithatogo/unimelb-thesis-template-typst"
SIDECAR = "latex-requirement-status.json"
WRAPPER = "verification-receipt.json"
MAX_ARTIFACTS = 4096
MAX_ARTIFACT_BYTES = 32 * 1024 * 1024
MAX_JSON_BYTES = 4 * 1024 * 1024
MAX_TOTAL_BYTES = 256 * 1024 * 1024
MAX_WRAPPER_BYTES = 1024 * 1024
NATIVE = {
    "verification": "verification/report.json",
    "pdf": "verification/Thesis.pdf",
    "provenance": "verification/provenance.json",
    "contract": "contract/latex-native-report.json",
    "first_replay_report": "replay-evidence/first-report.json",
    "first_replay_pdf": "replay-evidence/first.pdf",
    "second_replay_report": "replay-evidence/second-report.json",
    "second_replay_pdf": "replay-evidence/second.pdf",
    "accessibility": "a11y-readiness.json",
    "rights": "rights-preflight.json",
}
GATES = (
    ("full-contract-acceptance", "unexecuted", "The native consumer qualifies metadata normalization and one metadata-only specimen."),
    ("institutional-approval", "unverified", "No institutional acceptance decision is recorded."),
    ("publication-rights", "unverified", "Synthetic rights preflight does not grant publication permission."),
    ("pdf-accessibility", "unverified", "Source-level tagging triage does not establish rendered PDF conformance."),
    ("independent-reproducibility", "unexecuted", "The retained replay pair uses the same job and toolchain."),
    ("release-authorization", "unverified", "No human release authorization is recorded."),
    ("rendered-specimen-retention", "uncollected", "The native metadata specimen PDF was temporary; only its reported digest is retained."),
)
PASS_CHECKS = (
    ("source-and-artifact-integrity", SIDECAR, "Clean source and exact available artifact bytes were checked."),
    ("latex-native-verification", NATIVE["verification"], "The retained example PDF matches the successful native report."),
    ("latex-contract-normalization", NATIVE["contract"], "All eighteen canonical input-case observations match the pinned fixture oracle."),
    ("latex-metadata-rendering", NATIVE["contract"], "The native report records one metadata-only rendered specimen; its PDF is uncollected."),
    ("latex-same-toolchain-replay", NATIVE["first_replay_report"], "The preserved pair agrees in normalized text and page count in the same job."),
    ("latex-provenance", NATIVE["provenance"], "Fresh native provenance binds the final example PDF and clean source."),
)
RENDERED_SCOPE = ["metadata.title", "metadata.author.student_record_name", "metadata.degree.course",
                  "metadata.academic_units[0]", "metadata.submission.month", "metadata.abstract"]
NOT_QUALIFIED = ["bibliography", "publication-rights", "PDF/UA", "PDF/A", "declarations",
                 "complete-institutional-policy", "cross-engine"]


def require(condition, code, message):
    evidence.require(condition, code, message)


def source_snapshot(root):
    def git(*args):
        try:
            return subprocess.run(
                ["git", "--no-optional-locks", "-c", f"safe.directory={root}", "-C", str(root), *args],
                check=True, capture_output=True, text=True, timeout=15,
            ).stdout.strip()
        except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
            raise evidence.ReceiptError("source-probe-failed", "Cannot establish the actual source identity.") from exc

    require(Path(git("rev-parse", "--show-toplevel")).resolve() == root,
            "source-root", "The receiver repository root is required.")
    revision, tree = git("rev-parse", "HEAD"), git("rev-parse", "HEAD^{tree}")
    require(evidence.GIT.fullmatch(revision) and evidence.GIT.fullmatch(tree),
            "source-identity", "Full actual Git identities are required.")
    require(not git("status", "--porcelain", "--untracked-files=all"),
            "dirty-source", "The receiver source must be clean.")
    return {"repository": REPOSITORY, "revision": revision, "tree": tree, "tracked_dirty": False}


def output_root(root):
    current = root
    for part in ("engines", "latex", "build"):
        current /= part
        require(not current.is_symlink(), "unsafe-output", "Evidence output parents cannot be links.")
    current.mkdir(parents=True, exist_ok=True)
    return current


def json_bytes(value):
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n").encode()


def write_json(root, name, value):
    target = root / name
    require(not target.is_symlink() and (not target.exists() or
            (target.is_file() and target.stat().st_nlink == 1)),
            "unsafe-output", "Receipt outputs cannot replace links or non-files.")
    data = json_bytes(value)
    descriptor, temporary = tempfile.mkstemp(prefix=".latex-receipt-", dir=root)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(data)
        os.replace(temporary, target)
    finally:
        Path(temporary).unlink(missing_ok=True)
    return hashlib.sha256(data).hexdigest()


def invalidate(root, moment):
    write_json(root, WRAPPER, {"schema_version": 1, "repository": REPOSITORY,
               "revision": "unresolved", "generated_at": moment.isoformat(), "result": "fail",
               "checks": [{"name": "receipt-production", "result": "fail",
                           "reason": "This export has not completed; no acceptance is established."}], "artifacts": []})
    previous = root / SIDECAR
    require(not previous.is_symlink() and (not previous.exists() or
            (previous.is_file() and previous.stat().st_nlink == 1)),
            "unsafe-output", "Previous sidecars cannot alias another input.")
    previous.unlink(missing_ok=True)


def collect(root, started):
    paths = set(NATIVE.values()) | {"coverage/coverage.xml"}
    require(len(paths) + 1 <= MAX_ARTIFACTS, "artifact-limit", "The native inventory plus sidecar is too large.")
    for name in ("verification", "replay", "replay-evidence"):
        directory = root / name
        require(not directory.is_symlink(), "unsafe-path", "Native artifact directories cannot be links.")
        for path in directory.rglob("*"):
            require(not path.is_symlink(), "unsafe-path", "Native artifacts cannot be links.")
            if path.is_file():
                paths.add(path.relative_to(root).as_posix())
                require(len(paths) + 1 <= MAX_ARTIFACTS, "artifact-limit", "The native inventory plus sidecar is too large.")
    contents, inventory, total = {}, [], 0
    for name in sorted(paths):
        path = evidence.confined_file(root, name)
        require(path.stat().st_mtime >= started.timestamp(), "stale-artifact",
                "Every exported artifact must have been written after this native job started.")
        per_file_limit = MAX_JSON_BYTES if name in NATIVE.values() and name.endswith(".json") else MAX_ARTIFACT_BYTES
        data = read_artifact(path, min(per_file_limit, MAX_TOTAL_BYTES - total))
        total += len(data)
        contents[name] = data
        inventory.append({"path": name, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)})
    return contents, inventory


def read_artifact(path, limit):
    """Bound allocation before reading and detect files that grow during reads."""
    require(path.stat().st_size <= limit, "artifact-limit", "An artifact or the complete bundle exceeds its byte limit.")
    with path.open("rb") as handle:
        data = handle.read(limit + 1)
    require(len(data) <= limit, "artifact-limit", "An artifact grew beyond its allowed byte limit.")
    return data


def report_pdf(report, data):
    require(report.get("schema_version") == 1 and report.get("status") == "passed"
            and data.startswith(b"%PDF-") and report.get("pdf_sha256") == hashlib.sha256(data).hexdigest()
            and type(report.get("pdf_bytes")) is int and report["pdf_bytes"] == len(data)
            and type(report.get("page_count")) is int and report["page_count"] > 0
            and isinstance(report.get("normalized_text_sha256"), str)
            and evidence.SHA.fullmatch(report["normalized_text_sha256"]),
            "native-pdf-mismatch", "A retained PDF does not match a successful native report.")


def validate_native(root, source, contents, upstream):
    documents = {role: evidence.parse_json_bytes(contents[path]) for role, path in NATIVE.items()
                 if not role.endswith("pdf")}
    require(all(isinstance(value, dict) for value in documents.values()),
            "invalid-native-report", "Native JSON reports must be objects.")
    final, first, second = (documents[key] for key in ("verification", "first_replay_report", "second_replay_report"))
    for report, role in ((final, "pdf"), (first, "first_replay_pdf"), (second, "second_replay_pdf")):
        report_pdf(report, contents[NATIVE[role]])
    require(first["normalized_text_sha256"] == second["normalized_text_sha256"]
            and first["page_count"] == second["page_count"]
            and type(first.get("replay", {}).get("pdf_bytes_equal")) is bool
            and first.get("replay") == {"status": "passed", "comparison": "normalized text and page count",
                                      "pdf_bytes_equal": first["pdf_sha256"] == second["pdf_sha256"]},
            "replay-mismatch", "The retained replay pair or its comparison disagrees.")
    provenance = documents["provenance"]
    require(provenance.get("schema_version") == 1 and provenance.get("status") == "evidence-only"
            and provenance.get("scope") == "same-run-validated-synthetic-PDF"
            and provenance.get("source_binding") == "fresh-verified-clean-checkout"
            and provenance.get("source") == {"revision": source["revision"], "tracked_dirty": False}
            and provenance["source"]["tracked_dirty"] is False
            and provenance.get("pdf") == {"sha256": final["pdf_sha256"], "bytes": final["pdf_bytes"],
                                         "page_count": final["page_count"],
                                         "normalized_text_sha256": final["normalized_text_sha256"]}
            and provenance.get("cross_environment_reproducible") is False
            and provenance.get("institutional_acceptance") is False
            and provenance.get("accessibility_conformance") == "unverified"
            and provenance.get("human_review") == "not-assessed",
            "provenance-mismatch", "Native provenance does not bind this clean source and final PDF.")
    expected_sources = {name: evidence.digest(evidence.confined_file(root / "engines/latex", name))
                        for name in provenance_manifest.SOURCE_FILES}
    require(provenance.get("sources") == expected_sources, "source-digest-mismatch", "Native source digests changed.")
    contract_root, _ = contract_consumer.pinned_inputs(upstream)
    fixtures = evidence.read_json(contract_root / "fixtures.json", contract_consumer.FIXTURES_SHA256)["fixtures"]
    expected_cases = []
    for fixture in fixtures:
        oracle = evidence.read_json(evidence.confined_file(contract_root, fixture["path"]), fixture["sha256"])["expected"]
        row = {"id": fixture["id"], "sha256": fixture["sha256"]}
        if oracle["result"] == "invalid":
            row.update(normalization="expected-invalid", rendering="not-applicable", error_code=oracle["error_code"])
        else:
            row.update(normalization="executed-pass", rendering="unexecuted", diagnostic_codes=sorted(oracle["diagnostic_codes"]))
        expected_cases.append(row)
    contract = documents["contract"]
    require(len(expected_cases) == 18 and contract.get("input_cases") == sorted(expected_cases, key=lambda row: row["id"])
            and contract.get("schema_version") == 1 and contract.get("status") == "passed"
            and contract.get("scope") == "latex-metadata-only-qualification-slice"
            and contract.get("latex_revision") == source["revision"]
            and contract.get("upstream_revision") == contract_consumer.UPSTREAM_REVISION
            and contract.get("contract_sha256") == contract_consumer.MANIFEST_SHA256
            and contract.get("fixture_manifest_sha256") == contract_consumer.FIXTURES_SHA256
            and contract.get("contract_version") == contract.get("adapter_version") == "1.0.0"
            and contract.get("contract_status") == "candidate-schema-api"
            and contract.get("full_contract_acceptance") == "unexecuted"
            and contract.get("rendered_scope") == RENDERED_SCOPE
            and contract.get("not_qualified") == NOT_QUALIFIED
            and all(contract.get(key) == "unverified" for key in
                    ("institutional_approval", "pdf_accessibility", "publication_rights")),
            "contract-mismatch", "Native contract identity, case inventory or qualification boundaries differ.")
    rendered = contract.get("rendered", {})
    chosen = next(row for row in expected_cases if row["id"] == "doctoral-monograph")
    require(contract.get("rendered_fixture") == chosen["id"] and contract.get("rendered_fixture_sha256") == chosen["sha256"]
            and rendered.get("rendering") == "executed-pass" and rendered.get("title_page") == 1
            and rendered.get("abstract_page") == 2 and rendered.get("metadata_fields") == 5
            and type(rendered.get("physical_pages")) is int and rendered["physical_pages"] >= 2
            and type(rendered.get("pdf_bytes")) is int and rendered["pdf_bytes"] > 0
            and isinstance(rendered.get("pdf_sha256"), str) and evidence.SHA.fullmatch(rendered["pdf_sha256"]),
            "render-observation-mismatch", "The native metadata rendering observation is incomplete.")
    accessibility, rights = documents["accessibility"], documents["rights"]
    require(accessibility.get("schema_version") == 1 and accessibility.get("status") == "tagging-unqualified"
            and accessibility.get("pdf_a_qualified") is False and accessibility.get("pdf_ua_qualified") is False
            and accessibility.get("requires_human_accessibility_review") is True
            and accessibility.get("requires_machine_validator") is True
            and rights.get("scope") == "rights-preflight-only" and rights.get("status") == "plan-only"
            and rights.get("release_authorized") is False and rights.get("requires_output_scan") is True
            and rights.get("human_permission_review") == "not-assessed",
            "qualification-promotion", "Readiness or preflight must not be promoted to conformance or release approval.")
    return contract


def produce(*, source_root, upstream, started_at, now=None):
    root = Path(source_root).resolve()
    output = output_root(root)
    invalidate(output, evidence.current_time(now))
    started = evidence.datetime_value(started_at)
    source = source_snapshot(root)
    contents, artifacts = collect(output, started)
    contract = validate_native(root, source, contents, Path(upstream))
    completed = evidence.current_time(now)
    require(started <= completed, "invalid-time", "Native execution cannot start after receipt generation.")
    require(source_snapshot(root) == source, "source-changed", "Source changed during export.")
    require(all(read_artifact(evidence.confined_file(output, name), len(data)) == data for name, data in contents.items()),
            "artifact-changed", "Native artifact bytes changed during export.")
    moment = completed.isoformat()
    gates = [{"id": name, "status": status, "reason": reason} for name, status, reason in GATES]
    sidecar = {"schema_version": 1, "kind": "umthesis-latex-evidence", "source": source,
               "generated_at": moment, "execution": {"started_at": started.isoformat(), "completed_at": moment,
               "scope": "same-job-native-evidence"}, "overall_result": "partial",
               "contract": {"revision": contract["upstream_revision"], "manifest_sha256": contract["contract_sha256"],
                            "fixture_manifest_sha256": contract["fixture_manifest_sha256"],
                            "version": contract["contract_version"], "status": contract["contract_status"]},
               "native": NATIVE, "normalization_cases": contract["input_cases"],
               "rendered_specimen": {"fixture": contract["rendered_fixture"], "fixture_sha256": contract["rendered_fixture_sha256"],
                                     "scope": contract["rendered_scope"], "observation": contract["rendered"],
                                     "pdf_retention": "uncollected", "contract_pdf_retained": False},
               "unresolved_gates": gates, "artifacts": artifacts}
    sidecar_size = len(json_bytes(sidecar))
    require(sidecar_size <= MAX_JSON_BYTES and sidecar_size + sum(item["bytes"] for item in artifacts) <= MAX_TOTAL_BYTES,
            "artifact-limit", "The linked native artifacts and sidecar exceed the consumer byte limits.")
    sidecar_hash = hashlib.sha256(json_bytes(sidecar)).hexdigest()
    wrapper = {"schema_version": 1, "repository": REPOSITORY, "revision": source["revision"],
               "generated_at": moment, "result": "partial",
               "checks": [{"name": name, "result": "pass", "evidence": path, "reason": reason}
                          for name, path, reason in PASS_CHECKS]
                         + [{"name": gate["id"], "result": "skip", "evidence": SIDECAR, "reason": gate["reason"]} for gate in gates],
               "artifacts": [{"path": SIDECAR, "sha256": sidecar_hash}]
                            + [{"path": item["path"], "sha256": item["sha256"]} for item in artifacts]}
    evidence.schema_check(evidence.load_profile()["central"], wrapper)
    require(len(json_bytes(wrapper)) <= MAX_WRAPPER_BYTES, "artifact-limit", "The central wrapper exceeds its byte limit.")
    write_json(output, SIDECAR, sidecar)
    write_json(output, WRAPPER, wrapper)
    return wrapper, sidecar


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, default=ROOT)
    parser.add_argument("--upstream", type=Path, required=True)
    parser.add_argument("--started-at", required=True)
    args = parser.parse_args(argv)
    try:
        wrapper, _ = produce(source_root=args.source_root, upstream=args.upstream, started_at=args.started_at)
    except (evidence.ReceiptError, contract_consumer.QualificationError, OSError, ValueError, KeyError, TypeError) as exc:
        print("LaTeX evidence export rejected: " + getattr(exc, "code", type(exc).__name__), file=sys.stderr)
        return 2
    print(f"LaTeX central receipt: {wrapper['result']}; full contract and human acceptance remain unresolved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
