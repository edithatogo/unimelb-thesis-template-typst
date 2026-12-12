# Quarto thesis starter

Write a structured thesis in Quarto and render it as a Typst PDF, LaTeX PDF or
HTML book. The root is a small starter; `example/` preserves the fuller scholarly
example with front matter, citations, figures, tables, equations and appendices.
Both use the same title-page implementation and metadata mapping.

## Tools and first build

Install [Quarto 1.11.9](https://github.com/quarto-dev/quarto-cli/releases/tag/v1.11.9).
It includes the Typst compiler. The ordinary synthetic examples do not need R,
Python packages or an AI service. Python 3 is used only by the verification tool.

```sh
quarto render --to unimelb-typst
quarto render example --to unimelb-typst
quarto render --to html
quarto render example --to html
```

Each project's output is in its `_book/` directory; PDF output is `thesis.pdf`.
The custom format name `unimelb-typst` selects the local thesis extension.
Plain `typst` selects Quarto's bundled book format and is a separate design.

LaTeX output requires a complete TeX Live installation with LuaLaTeX and SVG
conversion (`rsvg-convert`). CI uses an immutable full TeX Live image.

```sh
quarto render --to pdf
quarto render example --to pdf
```

## Verification

Install qpdf and Poppler (`pdfinfo` and `pdftotext`), then run:

```sh
python scripts/verify.py --format unimelb-typst
python scripts/verify.py --format html
python scripts/verify.py --format pdf
```

Each invocation copies the source to a fresh temporary directory, renders both
books and inspects the resulting artifacts. PDF checks require a valid document,
page inventory, title/author/degree/school on the first page and front matter.
Unresolved cross-references fail verification. A successful synthetic build is
not institutional approval, rights clearance or an accessibility certificate.

## Authoring and customization

Edit each book's `_quarto.yml` for title, author, date, academic metadata and
chapter order. Keep an appendix only in `book.appendices`. Content belongs in
`preamble/`, `chapters/` and `appendices/`; bibliography paths are relative to the
book root. Figure paths are relative to their chapter and are case-sensitive.
The example uses a synthetic SVG instead of requiring a University logo.

`_extensions/unimelb/` contains the Typst template and Quarto metadata partial.
The nested example registers those same files, avoiding duplicated template code.
`templates/thesis.typ` retains the original `project()` compatibility import.
`templates/before-body.tex` customizes the LaTeX title page while keeping Quarto's
maintained document, bibliography, cross-reference and package scaffolding.
The former minimal `templates/unimelb.tex` is retained for provenance but is not
the active PDF template.

The synthetic example's R and Python listings are displayed source. Enable
execution explicitly for an author project and manage its actual runtime and
data dependencies separately. Do not commit private thesis or research data.

The older [roadmap](ROADMAP.md) is retained as historical intent; unverified
compliance claims and estimated dates are not acceptance evidence. The current
consolidation programme is in the receiving
[Typst repository](https://github.com/edithatogo/unimelb-thesis-template-typst/pull/43).

## Implementation references

- [Quarto custom Typst formats and template partials](https://quarto.org/docs/output-formats/typst-custom.html)
- [Quarto book output, metadata and output paths](https://quarto.org/docs/books/book-output.html)
- [Quarto cross-references](https://quarto.org/docs/authoring/cross-references.html)

## License

The MIT notice in [LICENSE](LICENSE) applies to this template. Retain it when
moving the engine into another repository. University branding is governed by
its separate copyright and branding conditions and is not licensed by this MIT
notice.

The synthetic process figure retains its editable SVG source and uses a 192 ppi PNG in the example book. This avoids the duplicate PDF transparency group produced by the current SVG-to-PDF/LuaLaTeX inclusion path; the PDF checker still rejects structural warnings.
