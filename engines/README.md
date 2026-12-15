# Thesis engines in one maintained workspace

Choose the format that fits the document and its collaborators. The maintained
Typst library and its small author starter remain at the repository root; the
complete LaTeX and Quarto donor source trees are preserved here.

| Engine | Starting point | Local verification | Best fit |
| --- | --- | --- | --- |
| Typst | [Root starter instructions](../README.md#start-an-independent-author-project) | `make verify` from the repository root | A compact native Typst project with the existing bounded document-contract, package and evidence controls |
| LaTeX | [LaTeX README](latex/README.md), `latex/example/Thesis.tex` | `make -C engines/latex verify` | Existing TeX manuscripts, class/style compatibility, bibliography and scientific-authoring workflows |
| Quarto | [Quarto README](quarto/README.md), `quarto/_quarto.yml` | `cd engines/quarto` then `python scripts/verify.py --format unimelb-typst`, `--format html`, `--format pdf` | Markdown book authoring with native Typst, LuaLaTeX and HTML outputs |

In preserved donor instructions, “repository root” means that engine's directory.
The receiver's top-level CI activates the native engine checks; nested donor
`.github/workflows/` files are retained as source history and are not separate
active workflows. The root CodeQL CI workflow also runs the preserved Actions/
Python standalone zero-findings gate with uploads disabled, alongside GitHub
default setup. Keep one top-level Renovate configuration and the receiving
Conductor context. Engine-specific instructions still govern their source.

## Licenses and provenance

The existing root Typst code remains Apache-2.0. The imported
[LaTeX](latex/LICENSE) and [Quarto](quarto/LICENSE) trees retain their MIT notices;
this consolidation does not relicense them. University names, logos and any
separately attributed third-party assets do not gain a new blanket permission.
The Typst package builder's explicit payload does not include these engines or
legacy assets.

The [source manifest](../provenance/thesis-consolidation/source-manifest.json)
records every donor path, Git blob, mode and SHA256 after substantive source PRs
were merged. Initial imports are byte-for-byte identical. Future deliberate
engine changes must retain those original identities and add documented
`adaptations` entries with the current SHA256 and reason; the integrity checker
rejects accidental omissions or unexplained drift.

[Release metadata](../provenance/thesis-consolidation/releases.json) preserves
LaTeX v1.2.0. Its original `Thesis.pdf` asset matches the published digest but is
truncated and fails PDF parsing; it is retained only as historical evidence.
Use a new verified build. Quarto had no published release to migrate.

The [donor issue snapshot](../provenance/thesis-consolidation/open-issues.json)
preserves unresolved maintenance requests. The
[receiving Conductor track](../conductor/tracks/thesis_consolidation_20261212/index.md)
records their disposition and the outstanding offline-security gates. Source
build success is not institutional submission approval, PDF/UA certification,
rights clearance, or successful deployment of the pending isolated security
runner.
