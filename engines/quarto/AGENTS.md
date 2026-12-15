# Agent instructions

This is a sole-maintainer Quarto thesis engine. Reconcile current main and open
work before editing. Preserve the MIT notice and separate branding conditions.
Keep examples synthetic and do not commit generated documents or tool runtimes.

Quarto 1.11.9 is the qualified compiler. Verify the actual fresh-source output:
`python scripts/verify.py --format unimelb-typst`, `--format html` and `--format pdf`.
The PDF lane requires qpdf/Poppler and the LaTeX lane requires complete TeX Live.
Record a missing runtime honestly; do not weaken tests or replace a native build
with a static check. Fix and resolve the existing review findings before merging.

Pin Actions, keep least permissions and one Renovate update bot, retain ordinary
privacy checks, and keep mandatory human reviews at zero. Agents may implement
authorized fixes and use isolated worktrees without repeating approval requests.
The receiving Conductor track is
`unimelb-thesis-template-typst/conductor/tracks/thesis_consolidation_20261212`.
The donor-only offline rollout was superseded under the owner's authorization;
the receiver's actual isolated-runner/image/model qualification remains open.
