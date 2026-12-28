# Solo-maintainer maintenance

Issue [#5](https://github.com/edithatogo/unimelb-thesis-template-typst/issues/5)
tracks source checks, protection settings, dependency updates and coverage.
The machine-readable [integration receipt](maintenance/issue-5-integration-receipt.json)
separates current implementation, service and settings evidence. Earlier
observations remain in the [historical receipt](maintenance/issue-5-receipt.json).
A committed ruleset file alone does not activate GitHub protection.

## Reproduce the checks

Install the tools and Python coverage dependency described in
[CONTRIBUTING.md](../CONTRIBUTING.md), then run from the repository root:

```sh
make verify
make coverage
```

The first command extends issue #4's canonical verification: unit tests, structural
and package checks, the bounded property suite, desired-policy validation, and
thesis/sample compilation with PDF integrity/text checks. The shared Typst matrix in Quality gates
separately checks formatting and all four thesis build profiles. It fails on any failing command.
The structural delimiter scan remains advisory; Typst compilation is the syntax
gate. Renovate, rather than the legacy package inventory script, checks updates.

Coverage is line and branch execution in `scripts/preflight.py`,
`scripts/check_packages.py`,
`scripts/validate_template.py`, `scripts/check_repository_policy.py`,
`scripts/thesis_contract.py`, `scripts/typst_contract_adapter.py`,
`scripts/native_evidence.py`, `scripts/package_template.py`,
`scripts/submission_policy.py`, `scripts/replay_build.py` and
`scripts/requirement_evidence.py`. Both the local report and Codecov's validation-tools
flag include these eleven helpers, with the existing 80% floors. Tests use synthetic
repositories, configuration fixtures and mocked compiler failures; the separate
build invokes real Typst. The report does not measure Typst/layout coverage, every Python helper,
or shell-script coverage. The contract-adapter, native-evidence, package, policy,
replay and requirement-evidence orchestration
and their fixture/PDF oracles are outside the coverage denominator; their actual
execution is retained separately by canonical verification. The native validator
covers strict JSON, local result schemas and source/output-bound dependency
inventories. Scoped helper coverage does not certify native documents, fonts or
complete replay; see [the native evidence guide](native-evidence.md). The package
helper covers audited archive/install behavior; real starter/watch/thumbnail
execution is recorded by [the packaging corpus](packaging.md).
The [dated policy helper](submission-policy.md) checks supplied records and actual
file identities while keeping approval authenticity and rendered compliance unresolved.
The requirement-evidence helper measures strict receipt consumption, source and
artifact identity, and conservative status reporting. Its synthetic file and Git
controls do not qualify native PDFs or programme acceptance; see
[the receipt guide](requirement-evidence.md).
Reports are written to `build/coverage.xml` and `build/coverage.json`.

The Maintenance workflow runs on every PR, pushes to main, merge groups,
manual dispatch and a weekly schedule. It retains coverage reports for 14 days;
the Quality gates workflow retains the compilation evidence and PDFs. The Maintenance workflow's separate upload job uses Codecov OIDC; only that job receives
`id-token: write`. Fork PRs still run checks and retain their evidence; they do
not enter the OIDC upload job. Upload errors fail the upload job.

## Local maintenance and dependency updates

For **Local agent maintenance**, the owner starts a `dry_run` on `main`.
Review the patch before turning `dry_run` off and `allow_write_branch` on.
The model runs again. Compare the new branch with the preview and run
`make verify` before opening a pull request.

Renovate's [Dependency Dashboard #7](https://github.com/edithatogo/unimelb-thesis-template-typst/issues/7)
was observed with current workflow and Typst dependencies on 15 November 2026
(Brisbane time). `renovate.json` already inherits
`github>edithatogo/renovate-config`. No Dependabot version-update file exists.
Dependabot security updates remain enabled until Renovate's effective
vulnerability processing is qualified; no security-update handoff is claimed.

GitHub Actions is the observed check producer (app ID 15368). The active
ruleset requires these exact contexts:

| Context | Purpose |
| --- | --- |
| `compile (default) / build` | Shared default-profile format/build/PDF check |
| `compile (draft) / build` | Existing draft-profile check |
| `compile (screen) / build` | Existing screen-profile check |
| `compile (print) / build` | Existing print-profile check |
| `privacy-and-secrets` | Existing Presidio and Gitleaks baseline |
| `Workflow lint` | Workflow syntax and shell validation from issue #4 |
| `Verify template and properties` | Canonical source, property, unit and PDF verification |
| `Python validation coverage` | Validation-tool tests, policy and coverage floor |

These contexts passed on qualified PR #12 source
`7e2d09c934c3c9805a222f39c6fd073885196b48`; the receipt records the runs and
active settings readback. Continue requiring completed, successful checks on
each proposed head and verify settings after any ruleset change. Check names
alone, skipped jobs and queued runs are insufficient.
CodeQL default setup and Codecov have also produced successful results, but
those results do not qualify later commits. Verify their current-head results
separately. The conditional offline security pipeline remains outside the
required list until its infrastructure and integration are qualified.
No bot receives a ruleset bypass.

## Verify and maintain protection

The intended configuration is
[`.github/rulesets/solo-maintainer.json`](../.github/rulesets/solo-maintainer.json).
It prevents default-branch deletion and force pushes, requires PRs and current
automated checks, requires review conversations to be resolved, and sets
mandatory approving reviews to zero. It adds no
CODEOWNERS or team-review gate. The sole recovery actor is repository owner
`edithatogo` (GitHub user ID 15080672), with audited `always` bypass rather than
`exempt` bypass.

[UMTHESIS GOV-01 and section 7](https://github.com/edithatogo/unimelb-thesis-template-typst/issues/13)
require conversation resolution while preserving zero mandatory approvals. The
policy validator rejects a missing pull-request rule and a false or omitted
`required_review_thread_resolution` setting. Verify the explicit `true` value
in the saved GitHub ruleset as part of settings readback.

The original baseline was unprotected and had no ruleset. The current
[solo-maintainer-main ruleset](https://github.com/edithatogo/unimelb-thesis-template-typst/rules/27266891)
is active. The retained full REST inventory was captured at
`2026-11-14T15:51:12Z`, including the owner bypass, conversation resolution
and all eight checks. That snapshot
matched the desired policy (exit 0); see the receipt for exact source and
observation identities. This is dated evidence, not continuous drift monitoring.

For a repository that has no ruleset, after every candidate context succeeds,
an administrator can import the JSON under **Settings → Rules → Rulesets**,
or create it with:

```sh
gh api --method POST repos/edithatogo/unimelb-thesis-template-typst/rulesets \
  --input .github/rulesets/solo-maintainer.json
```

Re-read the ruleset list first. If this named ruleset now exists, compare its
full settings and update its existing ID rather than creating a duplicate.
Do not create an admin credential or grant additional app access just to run
this command in CI. GitHub's [rules REST API](https://docs.github.com/en/rest/repos/rules)
requires administration write permission for activation.

Export every full applicable ruleset, including bypass actors, into a JSON
array. The collection/list response contains summaries and is insufficient
when the list is nonempty. Then compare the fresh snapshot:

```sh
python3 scripts/check_repository_policy.py \
  --desired .github/rulesets/solo-maintainer.json \
  --observed build/observed-rulesets.json
```

The checker returns 0 for a matching supplied snapshot, 1 for drift, and 2 for
unknown/unreadable evidence. With `--desired` alone, success validates only the
intended policy. The checked-in empty historical baseline should still produce drift:

```sh
python3 scripts/check_repository_policy.py \
  --desired .github/rulesets/solo-maintainer.json \
  --observed docs/maintenance/issue-5-observed-rulesets.json
```

The [qualified snapshot](maintenance/issue-5-qualified-rulesets.json) retains
the full ruleset readback at its recorded observation. To reproduce that comparison, use
that file as `--observed`; the empty baseline above is deliberately different.

Record the observation time, exact source commit, URLs, ruleset ID and outcome
when updating the receipt. This offline checker does not prove snapshot
freshness or cover separate legacy branch-protection settings; inspect those
as well. HTTP 403/404 and missing bypass evidence remain unknown.

Every observed ruleset must have recognized target/enforcement values and
correctly shaped fields before comparison. Malformed secondary observations
remain unknown even when the named policy matches. Additional active branch
or push rulesets yield drift for review because they can constrain main-branch
updates. Valid tag rulesets and non-enforcing (`disabled`/`evaluate`) secondary
rulesets are outside this branch-policy inventory; inspect release-tag rules
separately. A match does not validate every possible GitHub rule parameter.

Use owner recovery only to repair a lockout or broken policy. Record the reason,
affected commit, checks available at the time and restoration in an issue/PR.
Restore normal checks after recovery. Routine dependency updates use the same
automated gates as other changes.

## Service qualification and retained boundaries

A successful coverage upload is only transport evidence. Verify that
[the Codecov repository](https://app.codecov.io/gh/edithatogo/unimelb-thesis-template-typst)
shows the report for the exact tested SHA, then inspect GitHub for the resulting
`codecov/project` or `codecov/patch` context. Keep the issue open until both
service activation and commit-status evidence are recorded.

The historical issue #5 implementation-head job log records **61 passing tests**.
Its three-tool coverage scope predates the shared contract validator; use the
current revision's nine-tool report for new qualification. Its coverage
artifact reports **97.74% combined line/branch coverage** (374/383 lines and 188/192 branches,
zero exclusions) under coverage.py 7.17.3 and Python 3.15.1. The artifact's
archive digest and exact source hashes are recorded in the receipt.
For source `7e2d09c934c3c9805a222f39c6fd073885196b48`, the
[OIDC upload](https://github.com/edithatogo/unimelb-thesis-template-typst/actions/runs/43609602102/job/132495689999)
succeeded. The [exact-source check inventory](https://api.github.com/repos/edithatogo/unimelb-thesis-template-typst/commits/7e2d09c934c3c9805a222f39c6fd073885196b48/check-runs?per_page=100)
records Codecov app ID **254**, successful `codecov/patch` check
**132503365652**, and **98.91% diff coverage** against the 80% target.
This is actual provider processing for that source revision.

[PR #12](https://github.com/edithatogo/unimelb-thesis-template-typst/pull/12)
merged as `937579897af22d7d28f20a49e94a1bdbe4e05855`, with the same source
tree `dad36e87cc3971538228056a04c091e59023ab98`. All five receiving workflows
now completed successfully: Quality, Maintenance, Privacy, CodeQL and the
dependency-graph update. The receiving coverage job independently ran all
61 tests on Python 3.15.1 and reproduced the same scoped coverage. Dependency
review and the extended corpus were expected push-event skips.

The [receiving OIDC upload](https://github.com/edithatogo/unimelb-thesis-template-typst/actions/runs/43613547923/job/132516395426)
succeeded at `2026-11-14T17:10:14Z`. GitHub's
[receiving commit statuses](https://api.github.com/repos/edithatogo/unimelb-thesis-template-typst/commits/937579897af22d7d28f20a49e94a1bdbe4e05855/statuses)
then recorded **codecov/patch: success**, status **58926800850**, from
**codecov[bot]** at `2026-11-14T17:10:25Z`. The
[exact-commit report](https://app.codecov.io/gh/edithatogo/unimelb-thesis-template-typst/commit/937579897af22d7d28f20a49e94a1bdbe4e05855)
reports unchanged coverage across the merge. This is a legacy commit status,
so checking only check-runs would miss it; its result is distinct from the
source PR's 98.91% patch measurement. The integration receipt retains both
producer representations and exact revisions.

The authenticated [Advanced Security settings](https://github.com/edithatogo/unimelb-thesis-template-typst/settings/security_analysis)
inspection on 15 November 2026 confirmed that private vulnerability reporting,
Dependabot alerts and secret push protection are enabled. Dependabot security
updates are also enabled, although no version-update configuration exists.
Renovate's inherited preset enables vulnerability handling; dashboard activity
alone does not establish its effective alert permissions or security-fix
execution. Preserve the existing security-update coverage until a replacement
is qualified, and do not claim that no security-update capabilities overlap.
Follow [SECURITY.md](../SECURITY.md) for confidential reports.
[PR #9](https://github.com/edithatogo/unimelb-thesis-template-typst/pull/9) retains
its isolated-runner, pinned-image, local-GLiNER and real-integration conditions.
The issue #5 changes do not satisfy those conditions.


## Thesis consolidation gate preservation

The receiving migration adds three native engine lanes and restores the donor's
standalone `CodeQL CI (actions)` and `CodeQL CI (python)` gates as a root workflow.
The pinned analyzer scans the receiving checkout and the preserved helper rejects
incomplete analysis or any findings. Its `upload: never` and
`upload-database: false` retain GitHub-managed default setup as the only native
code-scanning upload route. The receiving desired ruleset includes the eight
existing checks, all three engine lanes and both standalone CodeQL gates.

At the 13 December 2026 settings attempt, GitHub required native account
reauthentication before saving the new required checks. The fresh readback still
contained the eight existing checks. Until a successful settings update and full
readback are recorded, this document does not claim enforcement of the five
additional checks. Every added job must nevertheless succeed on the exact
receiving candidate before this migration is merged.
