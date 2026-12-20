# Thesis dependency and design assessment — 13 December 2026

This consolidation keeps three usable authoring engines in one maintained
workspace. “Current” below means the latest stable version observed in the
linked primary source on this date. A newer version is accepted only with native
qualification of the features this repository actually supplies. No new service,
model subscription, or second package-update bot is introduced.

## Selected toolchain

| Component | Selected version or immutable identity | Reason and qualification boundary |
| --- | --- | --- |
| Typst | [0.15.1](https://github.com/typst/typst/releases/tag/v0.15.1) | Current stable native compiler; existing compiler/package interface retained. Thesis, sample, profiles and bounded negative fixtures exercise actual PDFs. |
| Quarto | [1.11.9](https://github.com/quarto-dev/quarto-cli/releases/tag/v1.11.9) | Current stable book authoring engine. Root and example render to native Typst, LuaLaTeX and HTML. The custom `unimelb-typst` extension uses current template partials rather than assuming a legacy full-template interface. |
| Full TeX Live container | [`xu-cheng/texlive-debian` current latest manifest](https://ghcr.io/v2/xu-cheng/texlive-debian/manifests/latest), SHA256 `78ac2204b8df113aca0561e8f173ad5b89ee51e90795173d2fe9bcf0fbce162e` | The registry still resolves latest to the existing qualified digest. Pinning preserves a complete LuaLaTeX, bibliography, glossary and scientific package environment. No individual TeX package is silently replaced inside this image. |
| Python | [3.15.2](https://www.python.org/downloads/release/python-3152/) | Installed locally and selected by receiving maintenance CI. Engine container orchestration uses the Python bundled with the pinned container, while the maintenance suite also qualifies current Python. |
| PDF inspection | [qpdf 12.4.3](https://github.com/qpdf/qpdf/releases/tag/v12.4.3), Poppler tools | The current official qpdf binary was downloaded with its published SHA256 and used locally. Hosted native lanes use distribution PDF validators inside their recorded environment. No structural warning is converted into a success. |
| Conductor | [0.4.1](https://github.com/gemini-cli-extensions/conductor/releases/tag/conductor-v0.4.1), Git `7a5c560a4fdf5297be58594cc37527eb12790272` | Actual upstream extension installed as a pinned submodule. Native Gemini CLI 0.73.0 registration lists it enabled; six command prompts and existing/new context tracks are checked. This proves installation and command loading, not an authenticated model inference or offline-security deployment. |

The new Quarto title-page mapping, article/book structure and figure fixes were
qualified on the source PR before import. The example retains an editable SVG
and uses its synthetic PNG rendering to avoid a duplicate `/Group` dictionary
emitted by the current SVG-PDF/LuaLaTeX path. qpdf remains strict.

## Current direct Typst packages

The [machine-readable observations](../tooling/typst-packages.json) retain one
primary [Typst package registry](https://github.com/typst/packages/tree/main/packages/preview)
API URL per package. All fourteen pre-existing direct dependencies were checked;
no package was added simply to enlarge the feature list.

| Package | Qualified pin | Existing purpose |
| --- | --- | --- |
| cetz | 0.5.3 | Drawing facilities |
| codly | 2.0.0 | Code presentation |
| i-figured | 0.2.4 | Figure facilities |
| tablex | 0.0.9 | Table helpers |
| unify | 0.8.1 | Unit notation |
| theorion | 0.6.0 | Theorem facilities |
| fletcher | 0.6.0 | Diagrams |
| lovelace | 0.3.1 | Pseudocode |
| numbly | 0.1.0 | Numbering |
| zebraw | 0.6.3 | Numbered code blocks |
| equate | 0.3.4 | Equation support |
| showybox | 2.0.4 | Highlighted boxes |
| codetastic | 0.2.2 | QR codes |
| glossarium | 0.5.10 | Glossary facilities |

Codly 2 removes the old `codly-init`/global setter interface. The integration now
uses its documented raw-block show rule, language setter and row-fill setter,
preserving inline code and the configured language metadata. See the
[upstream migration guide](https://codly.dherse.dev/migration-1.3.html).
The full native thesis/sample and existing fixture corpus passed after this API
adaptation, rather than accepting a version-string edit alone.

`scripts/check_packages.py` now checks the maintained package payload's actual
direct imports against those dated observations. It rejects missing, unexpected,
conflicting or changed pins and unsafe source links. It explicitly does not
pretend to query today's registry on an offline CI run or claim to detect unused
imports. The native verifier separately records its actual package closure.
Historical source material and the imported engines do not overwrite the Typst
runtime's direct-package observations.

## Python validation dependencies and Actions

The installed current validation set is `coverage==7.18.0`,
`jsonschema==4.26.0`, `attrs==26.1.0`, `jsonschema-specifications==2025.9.1`,
`referencing==0.37.0`, `rpds-py==2026.9.1`, and `rfc3986-validator==0.1.1`.
`typing-extensions==4.16.0` remains conditional for Python below 3.13.
Each version was checked against its package's official PyPI JSON endpoint;
examples are [coverage](https://pypi.org/pypi/coverage/json),
[jsonschema](https://pypi.org/pypi/jsonschema/json),
[rpds-py](https://pypi.org/pypi/rpds-py/json), and
[typing-extensions](https://pypi.org/pypi/typing-extensions/json).

Receiving actions use full Git SHAs. Updated direct action pins include
[setup-typst 5.3.3](https://github.com/typst-community/setup-typst/releases/tag/v5.3.3),
[upload-artifact 7.0.2](https://github.com/actions/upload-artifact/releases/tag/v7.0.2),
and [action-gh-release 3.0.5](https://github.com/softprops/action-gh-release/releases/tag/v3.0.5).
Existing current checkout 7.0.1, setup-python 7.1.0 and harden-runner 2.24.0 remain
pinned. Release publication remains tag-only. Shared repository-standards
workflows stay on their existing qualified immutable revisions until a new
central receiving commit is independently qualified; a moving main reference is
not substituted for that evidence.

The restored standalone CodeQL gate pins the current official v4 action to
`819595899d1cfe1cc8699600736abce75d59edb3`. The observed
[v4 tag](https://api.github.com/repos/github/codeql-action/git/ref/tags/v4)
peeled through its
[annotated tag object](https://api.github.com/repos/github/codeql-action/git/tags/89716f1c7b395d312f59b6b513cd0a36c87abca5)
to that commit. Security-extended Actions and Python queries must produce
complete zero-findings standalone SARIF. Uploads remain disabled so GitHub's
existing default setup continues to own native code-scanning uploads.

## Useful choices and explicit limits

Typst remains the default small author starter: local package installation,
explicit resource ownership, bounded verification and existing semantic controls
already fit a sole developer with agent assistance. LaTeX remains valuable for
existing manuscript/class integrations and its science, provenance, rights-plan
and canonical contract consumers. Quarto provides a real multi-format book path
for Markdown collaborators. Keeping those engines separate preserves their
interfaces and licenses without forcing one authoring language on every project.

The agent workflow uses durable Conductor context, scoped worktrees, expected-head
leases, independent agent review and native CI with zero mandatory human
approvals. It does not add another task framework or update bot. R code in the
Quarto demonstration is displayed statically by default; executable analysis can
be enabled deliberately in a research project's own qualified environment.

Experimental Typst web export remains experimental. Its synthetic export
compiles, but the existing conservative bundle validator rejects the current
active styling/content; no publication or accessibility claim follows. PDF/UA,
institutional submission approval, automatic rights clearance and complete
UMTHESIS programme acceptance also remain outside the observed build evidence.
The receiver's offline-security PR #9 still requires its real isolated runner,
image/model provenance and vulnerability/privacy/integration evidence. Donor-only
rollout drafts were superseded under the owner's approval, with those unfinished
requirements retained in the receiving track.

## Native formatter and Quarto partials

The first receiving profile check exposed a real language-boundary defect: the
older shared formatter walked into Quarto's Pandoc template partials. The
[current typstyle 0.15.4 release](https://github.com/typstyle-rs/typstyle/releases/tag/v0.15.4)
provides ignore-aware directory discovery; its Linux musl binary is pinned to
SHA256 `3a07eccb9e7153354015b13911a50cbcc07c2b10afaf753e1f41e54076793537`.
The receiver excludes exactly its two declared Quarto template-partial files
from that formatter, while its actual native Quarto render lanes still check
them. All native Typst library, starter and fixture files remain in formatter
scope. The [versioned upstream documentation](https://github.com/typstyle-rs/typstyle/blob/v0.15.4/README.md)
explains that directory discovery applies `.ignore` even to tracked files.
