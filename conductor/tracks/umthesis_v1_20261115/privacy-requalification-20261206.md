# Exact-source privacy requalification — 6 December 2026

Refs [repository-standards #6](https://github.com/edithatogo/repository-standards/issues/6)
and [central PR #353](https://github.com/edithatogo/repository-standards/pull/353).
This narrow downstream increment starts at `5bad406d03a098e1002aee7cbe776a47158fb77e`.
All five open PR file inventories checked; no overlap with this workflow
or new note. Existing #38 owns the active shared plan; do not overwrite
that plan, #9's offline-security hold or any document rendering/rights work.

The [1 December full-history privacy run](https://github.com/edithatogo/unimelb-thesis-template-typst/actions/runs/46751789152/job/143016611762)
reported one blocking AU_TFN-pattern match in the immutable public source,
28 advisories, 632 selected text/blob records, 415 scanned, coverage
incomplete and reported skips capped. The total job took about 53 seconds.
The reviewed span is the exact public institutional ABN suffix, not a
personal TFN. Central #353 is now received at
`d74b16bf4572bfd4e2bed7d81bb304e2a2ad813d`; all 13 observed exact-head checks and independent
review passed, including native real-recognizer controls and the exact
registry entry. The receiving central privacy and behavioral workflows
also passed. No blanket detector exception or altered historical source.

Repin the existing shared standalone Presidio/Gitleaks composite action
to this immutable receiving policy. Keep its original triggers, read-only
permissions, full checkout, profile input and runner. Explicit full mode
is intentional for this small template: a normal incremental PR that
changes only the pin cannot demonstrate the historic blocking match is
now correctly reviewed. Full mode uses the existing action input, no
new job, scheduler, recognizer or local allowlist. This stronger
consumer-specific scope may increase ordinary scan time; observe actual
runtime and review if necessary. All selected-scope skips, unreviewed
findings and coverage limitations remain visible. Preserve actual
full-history receiving evidence separately from compilation and other
CI; do not close the central #6 acceptance until those gates pass.

The central offline image artifact is runtime evidence only: eight
controls passed but 200 vulnerability matches, 59 high, zero ignored,
review/release unqualified. This PR pins the standalone privacy action,
not the offline image or general security-release candidate.
