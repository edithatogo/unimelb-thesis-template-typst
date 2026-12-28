# Implementation plan

- [x] Audit thesis engines, licenses, current main and open work. Donors are MIT;
  Typst receiver is Apache-2.0. Branding retains separate restrictions.
- [x] Reconcile existing substantive PRs before source import. LaTeX #38, #29,
  #28, #34, #30, #33 and #32 merged; Quarto #7, #11, #16 and #17 merged;
  Typst #40, #41, #38 and #39 merged. All were checked on their exact source
  candidate before normal merging. LaTeX and Quarto have no open donor PRs.
- [x] Install upstream Conductor 0.4.1, preserve UMTHESIS history, complete native
  context and verify extension registration/command loading. Pinned checkout and
  both tracks pass `scripts/conductor_runtime.py check`; Gemini CLI 0.73.0 links
  the actual upstream extension and lists it as enabled, with its GEMINI.md loaded.
- [x] Transfer donor-only offline draft requirements and publish this track before
  closing those drafts using the user's approved supersession disposition.
- [!] Receiver offline rollout remains unexecuted: qualified isolated runner,
  approved image/model and vulnerability/privacy evidence are still required.
- [x] Import exact merged LaTeX/Quarto trees with separate licenses and a complete
  source manifest: LaTeX 846566cac172774d8d5a0168e9ea9fb7120cb84c (87 files),
  Quarto ba1bbc0d3122ec3897f96228c5dc1cf004dde2cb (54 files). No source adaptation.
  Preserve release metadata/bytes and unresolved issue bodies; the historical
  LaTeX v1.2.0 PDF is explicitly invalid and is not build evidence.
- [x] Install the qualified dependencies, document alternatives and exclusions,
  and pass source/native/coverage/receiving checks on the exact candidate.
- [x] Receive existing PR #44 at `173e178cf6b01c06fde78ed8d8cc3497826edb28`
  after all 19 applicable candidate checks passed; all 17 applicable receiving-main
  checks subsequently passed. At that checkpoint eight contexts were enforced;
  the five additional desired native/security contexts also passed. Their later
  activation is recorded in the current qualification below.
- [x] Activate and independently read back all thirteen desired required check
  contexts in receiver ruleset 27266891 on 17 December 2026, preserving the
  existing solo-maintainer protection and recovery policy.
- [~] Preserve the LaTeX replay pair before the later provenance build resets its
  working evidence, retain it in the receiving artifact, and carry the unfinished
  donor #18 requirements into the existing receiver UMTHESIS ownership. Qualify
  the new receiving workflow on its own candidate and receiving revisions.
- [ ] Give the owner a donor-by-donor go/no-go receipt after receiving, consumer,
  history and release checks. The owner will handle eligible retirement on the
  Mac. No visibility, archival or deletion action is authorized in this chat.

## Owner-dispatched maintenance, 28 December 2026

- [x] Match the published heading to its preview and document [the owner workflow](../../../docs/maintenance.md#local-maintenance-and-dependency-updates).
  On `7416a57`, the [first preview](https://github.com/edithatogo/unimelb-thesis-template-typst/actions/runs/52373565773)
  removed the Renovate paragraph and was rejected. The [insertion preview](https://github.com/edithatogo/unimelb-thesis-template-typst/actions/runs/52374211476)
  preserved that paragraph. Two attempts to regenerate the insertion
  ([first](https://github.com/edithatogo/unimelb-thesis-template-typst/actions/runs/52374797537),
  [second](https://github.com/edithatogo/unimelb-thesis-template-typst/actions/runs/52375840321))
  reached the step limit without publishing. The [heading preview](https://github.com/edithatogo/unimelb-thesis-template-typst/actions/runs/52376774574)
  and the [new branch](https://github.com/edithatogo/unimelb-thesis-template-typst/actions/runs/52377200664)
  matched across the full Git tree. The integrator applied the verified
  insertion to the same document. Check the combined revision and its
  receiving commit separately. Release and manuscript approval stay open.

## Current receiving qualification — 17 December 2026

Live receiver ruleset [27266891](https://github.com/edithatogo/unimelb-thesis-template-typst/rules/27266891)
now enforces all thirteen contexts in the versioned policy. The saved settings
were independently read back with provider `updated_at`
`2026-12-17T08:46:35.817+11:00`. Every required check is bound to GitHub Actions
app `15368`; strict current-base checks, zero mandatory approvals, required review
conversation resolution, force-push/deletion protection and owner recovery remain
in place.

The five additional enforced contexts are `LaTeX engine and preserved capabilities`,
`Quarto Typst and HTML books`, `Quarto LuaLaTeX books`, `CodeQL CI (actions)` and
`CodeQL CI (python)`. Their activation closes the gap between the eight
previously enforced checks and thirteen desired checks. The earlier reauthentication obstacle is resolved; it is retained
below only as historical evidence. This settings readback does not qualify the
new replay-retention candidate or complete the remaining thesis programme.

## Historical candidate qualification — before receiving PR #44

The observations in this section describe the earlier candidate and settings.
The receiving-main receipt and current thirteen-check readback supersede them.

Conductor preparation PR #43 merged as b8c8f186fb47d5f4814470aa3f49d1a0e9fd6e09
with all ordinary exact-head checks passing, including actual native receipt and
tamper qualification. The new import/dependency candidate must pass the same
checks plus its LaTeX and Quarto native lanes before merge/retirement. The desired
ruleset adds those three engine checks; active GitHub enforcement must be read
back after the candidate supplies real check names. No donor retirement is
claimed by this source-level record.

[Dependency choices](../../../docs/dependency-assessment-2026-12-13.md) record
current official versions and their limits. [Backlog](backlog.md) preserves the
open donor requests without declaring them complete.

Receiving import PR #44 is published. Its first candidate
6b058794a8ce198894c35a99b4a2abf5077a710c passed all three new native engine lanes,
full Typst verification and actual receipt/tamper controls, coverage, privacy and
CodeQL. Four profile wrappers identified the shared formatter's incorrect scope
over Quarto partials. The scope-aware formatter update must pass before the
receiving PR is merged; this failure is not waived.

Typstyle 0.15.4 correctly honors the two partial exclusions. Its formatter
generated mechanical inline-code block layout updates in seventeen native Typst
files; the exact formatter now passes locally without changing imported donor
bytes. Full receiving checks remain mandatory on the resulting commit.


Exact receiving candidate fa10e840cfa9d2c1dad7b5871c55fd38a4356d70 passed all
four Typst profiles, three native engine lanes, full verification and ordinary
checks. Codecov's separate patch result reported 77.50% against the unchanged
80% floor; the follow-up adds real malformed-inventory, trusted-registry and CLI
behavior tests. Review also identified the inert nested donor CodeQL workflow.
Its Actions/Python standalone zero-findings contract is activated at root with
the adjusted helper path, current pinned analyzer and uploads still disabled.
Both new jobs and coverage must qualify before merge. The five added desired
required checks are not yet active: GitHub's save requires account reauthentication
and the settings readback still contains the original eight checks.

## Historical preparation — before PR #44 reception on 15 December 2026

The preceding results describe earlier source candidates. Fresh Git and
authorized GitHub API observations still find open, unmerged PR #44 at
`3807e136f1403b4a43c80fee80ae19028b2bdcd7` and main at
`a993b442fad7565db271dcdeaf9f874e6501fc83`. Main has no imported engines.
That existing PR head has 19 successful checks and one event-skipped extended
property job. GitHub reports its merge state as dirty; the old checks do not
qualify the local reconciliation or the forthcoming updated head.

- [x] Reconcile current main locally with the existing candidate, preserving its
  `utils/style.typ` bytes: the candidate already contains main's three updated
  package pins. This changes local ancestry without changing the candidate tree.
- [x] Add preserved-release byte, size and path checks with corruption, truncation,
  traversal, symlink and duplicate-entry regression cases. Historical release
  metadata and donor source bytes remain unchanged.
- [x] Bind the shared Typst workflow to received standards commit
  `c8ca38b069c7388303863fdc2d80080303dca2f9`; its workflow blob is identical to the
  previously reviewed `61bb1a8d74bf58400111444bc1eb70162d83ee24` source.
- [x] Record locally available verification and packaging results in the
  [receiving reconciliation](receiving-reconciliation-2026-12-15.md).
- [x] Read back active ruleset 27266891: eight required contexts, strict current
  base, zero mandatory approvals and required review-thread resolution. The
  proposed thirteen-context file is still not active; no settings were changed.
- [x] Complete the current donor release inventory and reconcile existing restore
  receipts. LaTeX advertises only v1.2.0 and its unchanged historical PDF;
  v1.2.1 is a preserved annotated tag with no GitHub release or attachments.
  Quarto advertises no releases. Both self-contained Git bundles passed an
  independent restore with full ref and tree equality. These results do not
  qualify receiving builds or authorize retirement.
- [!] Keep Conductor PR #45 on hold. It changes only the gitlink from locked
  `7a5c560a4fdf5297be58594cc37527eb12790272` to
  `6e8f9a860bcdd6a2c423473c12e745200688c633`; template verification and Python
  coverage fail on its exact head. The existing paired gitlink/lock is retained.
- [!] Preserve updated-candidate CI, receiving-main and offline-security
  qualification gates. Root may integrate the existing PR
  after its ordinary checks pass; this local preparation is not receipt and
  does not retire donors.

## Received source — 15 December 2026

The [receiving-main receipt](receiving-main-2026-12-15.md) supersedes the
preparation-only state above. Both engines are received and their native and
preservation checks passed. The track remains open for owner-managed retirement
and the unchanged offline-security obligations; neither operational security
deployment nor whole-programme thesis acceptance is inferred.

## Replay evidence follow-up — 17 December 2026

At receiving revision `b4f7b155d25c9cca83cf845a0efc7234d20666f4`, the
[native LaTeX job](https://github.com/edithatogo/unimelb-thesis-template-typst/actions/runs/49532354722/job/152499683532)
passed replay, but its subsequent fresh provenance build cleared both verifier
working directories. The downloaded receiving artifact therefore retained the
later provenance build and lost the replay reports and PDFs. The native log's
replay success remains valid within its same-toolchain scope; the missing
retained pair is a separate evidence-preservation defect.

The receiving workflow candidate now copies the two original reports and PDFs
into `engines/latex/build/replay-evidence/` immediately after successful replay,
before later native stages can reset those directories. It retains their exact
bytes in the existing LaTeX artifact and stops on a missing input or an existing
snapshot destination. The imported verifier's stale-output cleanup is unchanged;
all 87 LaTeX and 54 Quarto source files still pass the original import manifest
with zero adaptations.

Four focused regression tests first failed on the missing preservation and then
passed. They execute the actual workflow commands, exercise the imported
verifier's real cleanup, check both PDF/report identities after the reset,
preserve an explicit false binary-equality result, and reject missing or reused
snapshot inputs. `python3 scripts/verify_thesis_imports.py` and
`git diff --check` also pass locally. These synthetic checks do not supply a new
compiler run or whole-programme acceptance. Fresh candidate and receiving-main
native jobs must retain both replay products before this follow-up is accepted.

The focused regression suite also passed on Python 3.15.3. Additional full local
`make verify` and `make verify-python` gates were not executed: the workspace
disconnected during provisioning of the declared pinned Python dependencies.
Native tooling was incomplete (`typst`, `qpdf` and `biber` were absent from the
checked command path). Preserve these capability gaps and require the native
GitHub full-suite and engine jobs on the candidate; the earlier receiving run
cannot qualify changed workflow bytes.

The [preserved backlog](backlog.md) now explicitly retains unfinished LaTeX #18
acceptance under the existing receiver UMTHESIS track and contract/evidence
owners. Neither its prior donor closure nor source reception completes those
requirements. Receiver settings activation is now verified as recorded above;
offline qualification, institutional decisions and owner-managed retirement
retain their existing boundaries.

## Central LaTeX evidence export — 17 December 2026

The receiver now supplies the LaTeX half of the existing central receipt
integration requested by
[repository-standards #5](https://github.com/edithatogo/repository-standards/issues/5).
`scripts/export_latex_receipt.py` runs after all native stages and emits the
unchanged central v1 `verification-receipt.json` plus the independently versioned
`latex-requirement-status.json` inside the existing LaTeX artifact. The imported
engine files and canonical contract remain unchanged.

The exporter binds the actual clean receiver commit and tree, the native job's
start and observed completion times, the pinned contract and all 18 canonical
normalization cases. It checks the final example PDF, provenance and retained
replay reports against their actual PDF bytes, preserves the replay's actual
binary-equality result, and inventories every available uploaded native file.
Input reads are limited to 4,096 linked artifacts including the sidecar, 32 MiB
per file, 4 MiB per JSON artifact and 256 MiB per bundle including the
sidecar. The central wrapper has its separate 1 MiB limit.
Changes during export, stale or missing artifacts, links, duplicate JSON keys,
wrong source identity, altered fixture outcomes and unsupported approval claims
prevent a partial receipt from being emitted. A new attempt invalidates any
previous successful output before reading its inputs.

The overall result remains `partial`. Six checks describe available native
evidence and seven skipped gates preserve full-contract acceptance,
institutional approval, publication rights, rendered PDF accessibility,
independent reproducibility, release authorization and metadata-specimen
retention. The native contract report records one rendered metadata-only
specimen, but its producer deletes that temporary PDF. The sidecar therefore
records `contract_pdf_retained: false` and `pdf_retention: uncollected`; the
separate retained example PDF is never substituted for it.

Fifteen focused exporter tests pass with the declared pinned Python dependencies
on Python 3.15.1, alongside the four replay-preservation tests. They check exact
native-byte inventory, source and case tampering, stale-output invalidation,
qualification limits and all three resource bounds. The earlier local
dependency-provisioning interruption has been resolved: `make verify-python`
passed 127 contract and 368 maintenance tests including the three boundary
cases. `make verify` passed its source, property and Python stages,
then stopped because the `typst` executable is unavailable. Native candidate
execution, artifact inspection, central-consumer verification and receiving-main
evidence remain required; these synthetic tests do not supply them.
