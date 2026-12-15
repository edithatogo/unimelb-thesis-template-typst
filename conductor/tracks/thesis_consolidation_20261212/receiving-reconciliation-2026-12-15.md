> Historical preparation record. PR #44 has since been received and qualified;
> see [the receiving-main receipt](receiving-main-2026-12-15.md) for current status.

# Thesis receiving reconciliation — 15 December 2026

## Source and ownership

This is a local continuation of the existing receiving PR, not a new integrator.
The canonical receiver remains `edithatogo/unimelb-thesis-template-typst`.

| Identity | Git observation |
| --- | --- |
| Existing PR #44 head and `migration/thesis-current-dependencies` branch | `3807e136f1403b4a43c80fee80ae19028b2bdcd7` |
| Current receiver main | `a993b442fad7565db271dcdeaf9f874e6501fc83` |
| Existing preparation merge #43 | `b8c8f186fb47d5f4814470aa3f49d1a0e9fd6e09` |
| Advertised PR merge ref | `bfef5e370ea150f086ae7a4b8bcee20432a7c709`, still using the preparation merge as its base |
| Local reconciliation merge | `a1ab26f74121a25bb4d35f882e87da999fe702ee`, parents are the PR head and current main above |

Main still has no `engines/` directory. A fresh merge calculation found one
conflict in `utils/style.typ`. The existing candidate already contains the cetz,
lovelace and glossarium pins added to main, plus its reviewed Codly adaptations.
Keeping that candidate file makes the local merge tree exactly equal to the
original candidate tree, `e82c9a8af9a3a7e987dcd705d7bb50bf44921894`.

Git observations establish source identity and ancestry. Authenticated `gh`
access remains unavailable, but the authorized existing GitHub connection now
supplies the [PR metadata](https://api.github.com/repos/edithatogo/unimelb-thesis-template-typst/pulls/44),
[exact-head checks](https://api.github.com/repos/edithatogo/unimelb-thesis-template-typst/commits/3807e136f1403b4a43c80fee80ae19028b2bdcd7/check-runs?per_page=100)
and [active ruleset](https://api.github.com/repos/edithatogo/unimelb-thesis-template-typst/rulesets/27266891).
PR #44 is open and unmerged, with `mergeable: false` and `mergeable_state: dirty`.
Its existing head has 19 successful check runs; only the extended property job
is skipped by its existing event condition. These results belong to `3807e136`,
not the updated local candidate. Review-thread resolution and all applicable
checks must be re-read on the final head before integration.

Ruleset `solo-maintainer-main` (27266891) is active on the default branch. It
requires the four `compile (...) / build` profiles, `Workflow lint`,
`privacy-and-secrets`, `Verify template and properties` and
`Python validation coverage`, each from GitHub Actions app 15368. It also requires
the current base and resolved review threads, with zero approving reviews.
The proposed thirteen-context ruleset remains unapplied. The branch endpoint
reports main protected; detailed classic-protection access returns HTTP 403.
These facts do not authorize settings changes or use of the owner's bypass.
The observed checks on main `a993b442` pass all eight enforced contexts, but that
main has no imported engines and cannot establish receipt of this work.

The owner now authorizes sequential source integration through the existing PRs
and ordinary checks, using Ponytail, with root as the sole integrator. The owner
will handle eligible donor retirement on the Mac. This local preparation does
not change visibility, archive or delete repositories. Package, release and
manuscript publication, new credentials, new spend, force pushes and security
bypass remain outside the authorization. The central programme's public
project-page fork relationship remains intact.

## Preserved source and releases

The source manifest remains unchanged: 87 LaTeX files from
`846566cac172774d8d5a0168e9ea9fb7120cb84c` and 54 Quarto files from
`ba1bbc0d3122ec3897f96228c5dc1cf004dde2cb`, with no source adaptations.
The existing release metadata and historical release PDF bytes also remain
unchanged. The import verifier now checks the recorded release asset's confined
path, byte size and SHA-256 alongside the source files. These checks establish
preservation only; they do not validate the historical PDF. Current attachment
inventory comes from the separate provider observations below.

The preserved v1.2.0 `Thesis.pdf` is 11,752 bytes with SHA-256
`65abe83cc0398ef8276c53d25c861228f49116c09a7c2e78d7a3790090a1ae1d`.
Its recorded invalid-historical-PDF status remains unchanged.

[Earlier Git tag evidence](../../../provenance/thesis-consolidation/git-release-evidence-2026-12-15.json)
records both v1.2.0 and v1.2.1 and retains its then-unverified attachment status.
The subsequent complete [LaTeX release enumeration](https://api.github.com/repos/edithatogo/unimelb-thesis-template-latex/releases?per_page=100)
finds one [v1.2.0 release](https://github.com/edithatogo/unimelb-thesis-template-latex/releases/tag/v1.2.0),
ID 246486593, with the sole asset `Thesis.pdf`, ID 292144998. A public download
with TLS verification enabled matches the 11,752-byte size, SHA-256 above and
existing receiving blob `0ae27db1941613bb2db344312c008694dabccbab` byte for byte.
The original bytes remain unchanged and invalid as a PDF.

The [v1.2.1 annotated tag](https://api.github.com/repos/edithatogo/unimelb-thesis-template-latex/git/refs/tags/v1.2.1)
remains `5f9d6f6de9317e327849c0f9c6cf412bd4c7aedc`. The
[tag-specific release lookup](https://api.github.com/repos/edithatogo/unimelb-thesis-template-latex/releases/tags/v1.2.1)
returns HTTP 404; together with the complete release enumeration, this resolves
the earlier unknown: no corresponding GitHub release or attachments are
advertised. The complete [Quarto release enumeration](https://api.github.com/repos/edithatogo/unimelb-thesis-template-quarto/releases?per_page=100)
is empty. These are the observed provider inventories on 15 December 2026.

The programme's existing `receipts/donor-recovery/manifest.json`, SHA-256
`7b19218dc8e62ab56776f9fb20c42e23d521f6ab3ef704b193d202168938a10f`,
records independently restored self-contained bundles. The LaTeX bundle covers
37 refs including both tags, is 1,349,908 bytes and has SHA-256
`231c7605dc83bd8c7b306b0318d67d970dbaa4ca3c468ee21921a58fb01f6fef`.
The Quarto bundle covers 16 refs, with no tags, is 1,056,943 bytes and has SHA-256
`7fdb866ceeba17991cc8d63830a34ef3d273071da8d414e6a3ce74449d8a37c9`.
Each passed `git bundle verify`, an independent bare restore,
`git fsck --full --strict`, full ref/default-ref equality and source-tree
equality. Fresh donor head observations match the admitted imports above.
The Git restore receipt and release-asset preservation resolve these specific
preservation checks; they do not establish receiving CI or donor retirement.

## Shared Typst workflow cutover

The prepared caller references the received standards commit, using an identical
workflow blob:

| Standards commit | `.github/workflows/typst-ci.yml` blob |
| --- | --- |
| Previously reviewed `61bb1a8d74bf58400111444bc1eb70162d83ee24` | `ad2d67ae85e6ddbd8faa0041cf9f43628c2064d1` |
| Received `c8ca38b069c7388303863fdc2d80080303dca2f9` | `ad2d67ae85e6ddbd8faa0041cf9f43628c2064d1` |
| Earlier observed standards main `a4622dbe7995f3762ef1573d931e2a77c554a96f` | `ad2d67ae85e6ddbd8faa0041cf9f43628c2064d1` |

All three blobs were read from freshly fetched Git objects. This binds the
consumer to received source without claiming a fresh hosted canary pass.

## Local verification

The implementation and workflow correction were checked at local commit
`746fac7d399c18166dfbfbaefbe55f4e2937a337`, tree
`353356598dc87de314d65fe3fc3f81f8dc528a09`, using Python 3.15.2 and every pinned
package from `requirements-dev.txt`. Two subsequent preservation regression
tests add malformed-metadata and CLI failure cases; they do not change runtime
source or the imported engines. The final receipt identifies the exact local
handoff commit and retains the complete command logs, including failures.

| Check | Observed local result |
| --- | --- |
| `python scripts/conductor_runtime.py check --track thesis_consolidation_20261212` | Passed against the actual pinned Conductor 0.4.1 checkout, gitlink, six commands and context |
| `python scripts/verify_thesis_imports.py` | Passed: all 141 donor files/modes and the recorded historical release asset match |
| `make verify` | Source/property checks, 127 contract tests and 347 maintenance tests passed; overall exit 2 because the required Typst executable is absent |
| `make coverage` | Passed with 94.11% coverage against the unchanged 80% floor; the same 347 maintenance and 127 contract tests passed |
| Preservation-helper regression cases | All 12 passed, including same-length corruption, truncation, path escape, symlink substitution, malformed metadata, duplicates and failure without a success receipt |
| Supplemental preservation-helper coverage | 87.95%; separate from the repository's existing coverage configuration |
| Imported LaTeX `make coverage` | Passed: 164 tests and 94% coverage |
| Imported LaTeX `make verify` | Failed native build; initial missing LuaLaTeX format was resolved locally, then compilation stopped at missing installed `tracklang.sty` |
| Imported LaTeX synthetic rights projection | Passed; this does not establish actual thesis rights or institutional approval |
| Quarto verification for `unimelb-typst`, `html` and `pdf` | Each failed because the required Quarto 1.11.9 CLI is absent |
| Local source package | Two byte-identical builds and a fresh install passed; all 50 installed payload files match their recorded sizes and hashes |

The source package contains 182,090 payload bytes in a 49,584-byte archive,
SHA-256 `d1529712a4b3f1e65a7d29a31c0fa0c5da7eae402d7da29544f645affcc3195d`.
This validates deterministic source packaging and installation. Native rendering,
registry submission and offline replay qualification remain false.

The shared execution disk required a sparse checkout omitting redundant font
ZIPs, the older Source Serif Pro distribution and duplicate TTF/variable-font
copies. Every source-package input and all 141 donor files were materialized.
No fresh native Typst rendering is claimed from that checkout.

For the LaTeX attempt, the existing installed TeX resources were made discoverable
with a task-local configuration and an explicitly generated `lualatex.fmt`.
The format was generated successfully by installed LuaHBTeX with shell escape
and Lua sockets disabled. The unchanged donor verifier then ran with shell escape
disabled and reached the absent `tracklang.sty` dependency. Scoped installed-file
and `kpsewhich` checks also found no `luaotfload-main.lua`; qpdf is unavailable.
No packages were downloaded for this TeX repair, no global configuration changed
and no PDF or native-gate success was fabricated. This local installed toolchain
is not the workflow's pinned hosted image.

## Gates retained

- Receiver PR #9's isolated-runner, immutable image, installed model,
  vulnerability/privacy evidence and failure-propagation qualification remain
  open. Routine local tests do not satisfy them.
- Conductor [PR #45](https://github.com/edithatogo/unimelb-thesis-template-typst/pull/45)
  remains open and blocked at `aa824483842666eb8555798939424e902816959f`. Its
  gitlink-only update to `6e8f9a860bcdd6a2c423473c12e745200688c633` leaves the
  existing lock unchanged; `Verify template and properties` and
  `Python validation coverage` fail on that head. The qualified 0.4.1 checkout
  and lock at `7a5c560a4fdf5297be58594cc37527eb12790272` remain paired here.
- Receiving PR #44's updated head, native engine checks, current required
  contexts and resolved review threads must be verified through the authorized
  GitHub connection before normal integration. Its old green checks cannot
  qualify a new commit.
- The received consumer workflow must run on the actual receiving candidate and
  main; identical source bytes do not provide hosted run evidence.
- Retain the verified Git restore receipts and complete observed release-asset
  inventory. Recheck donor heads and releases before any separate owner-managed
  retirement; current preservation evidence does not replace receiving or
  consumer qualification. The canonical receiver is retained.
