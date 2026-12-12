# Repository instructions

This is a solo-maintainer thesis workspace with a Typst library and LaTeX/Quarto engines. These instructions apply to the
whole repository. Keep changes focused and preserve existing thesis interfaces.

## Agent workflow and ownership

Read [Conductor context](conductor/index.md), its track registry and the relevant
active track before substantial work. The installed upstream extension is pinned
in `.repo-tools/conductor`; initialize it with `git submodule update --init`.
Preserve the existing UMTHESIS track and record accepted outcomes, exact source
identities and receiving checks. Do not create duplicate plans for the same work.

The sole maintainer authorizes outcomes; agents carry out authorized reversible
implementation, tests and reconciliation without repeated approval requests.
Delegate independent work with explicit path ownership and isolated worktrees.
Refresh current heads before publishing and use expected-head leases. Keep
mandatory human approvals at zero, with independent agent review for material
changes where useful. Do not invent completion evidence or weaken a failed gate.

The consolidation track owns donor import and retirement sequencing. Source PRs
must be reconciled before imports; preserve per-engine license/provenance.
Donor-only offline drafts may be superseded under the owner's recorded approval,
while this receiver's PR #9 and its real qualification gates remain open.

## Scope and sources

- `thesis.typ` and `sample-chapter.typ` are the primary build inputs.
- `lib.typ`, `utils/`, `layouts/`, `pages/` and front/end matter define the template.
- `scripts/` contains maintenance and validation tools; `tests/` tests those tools.
- `typst.toml` records the package and Typst version.
- `engines/latex` and `engines/quarto` contain imported maintained engines; their
  own instructions and licenses apply. Run their commands from each engine root.
- `provenance/thesis-consolidation` preserves original source and release identity.
  Keep original donor hashes; document intentional later changes as adaptations.
- Read the issue, current main, open PRs and relevant instructions before editing.
  Preserve other contributors' work and reconcile overlapping ownership.
- Keep examples and tests synthetic. Never commit private theses, research data,
  credentials, personal notes or generated PDFs containing private material.

## Validation

Run `make verify` from the repository root. It runs Python tests, template and
package checks, bounded properties, desired ruleset validation and thesis/sample
PDF validation. The existing Typst CI checks formatting and all four thesis
profiles. See [CONTRIBUTING.md](CONTRIBUTING.md) for tools.

Use `make verify-python` or `make verify-typst` for focused development;
complete `make verify` before declaring the Typst change verified. For engine
changes, also run the relevant native lane in `.github/workflows/thesis-engines.yml`.
Run `python scripts/verify_thesis_imports.py` to detect missing or unexplained
source drift. Inspect affected PDF
pages when layout changes. Report exact commands, commit and hosted run links.
If a runtime or service is unavailable, state what was not executed.

`make coverage` measures the Python validation tools listed in the coverage
configuration. It does not measure Typst layout correctness or every helper.
A valid desired ruleset file does not prove that GitHub has activated it.

## Automation and maintenance

- Fail closed on compilation, validation, test and coverage errors. Fix failures;
  do not weaken gates, delete tests or turn errors into warnings to obtain green CI.
- Keep mandatory approving reviews at zero. Do not introduce CODEOWNERS approval,
  required reviewers or team gates.
- Require only checks demonstrated on the proposed commit, with stable names and
  the expected app identity. Keep bots subject to the same automated gates.
- Pin external Actions to full commit SHAs and use the minimum job permissions.
  Publishing remains tag-only; ordinary branch pushes must not publish releases.
- Keep Renovate's shared preset and verify bot health before changing updater
  coverage. Do not create competing dependency bots.
- Preserve the offline-security provisioning and integration conditions in
  [PR #9](https://github.com/edithatogo/unimelb-thesis-template-typst/pull/9).
  Cancelled or unexecuted offline jobs are not passing evidence.
- Retain owner recovery for emergencies, record why it was used and restore
  normal checks afterwards. Never use recovery to disguise a failed check.

See [SECURITY.md](SECURITY.md) for confidential reports and
[docs/maintenance.md](docs/maintenance.md) for ruleset activation and drift evidence.
