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
- [~] Install current qualified dependencies, document useful alternatives and
  exclusions, run source/native/coverage/receiving checks on the exact candidate.
- [ ] Merge receiving PR and record main-branch checks; root may then make verified
  donors private and archive them. No donor has been retired by this track yet.

## Current receiving qualification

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
