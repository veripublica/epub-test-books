# A guide `reference` that points to a CSS file

- Book: `guide-href-css.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.6/guide-href-css/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1034
- Issue: [#1034](https://github.com/veripublica/epub-test-books/issues/1034)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

OEBPS/style.css is added to the manifest, and the href of the reference in the package document's guide points to it. The book is guide-valid with that one href changed. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. style.css is in the manifest but is not an OPS Content Document. It is the guide counterpart of ncx-src-css, which does the same with an NCX content element.

## Question

`OEBPS/style.css` is added to the manifest, and the `href` of the `reference` in the package document's `guide` points to it. The book is `guide-valid` with that one `href` changed. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.6`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.6):

> Each reference must have an href attribute referring to an OPS Content Document included in the manifest […]

## Expected result

Invalid. `style.css` is in the manifest but is not an OPS Content Document. It is the guide counterpart of `ncx-src-css`, which does the same with an NCX `content` element.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i guide-href-css.epub -u --advisory` | ERROR OPF-032, USAGE ADV-010; INVALID | `guide-href-css.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck guide-href-css.epub -u` | ERROR OPF-032; INVALID | `guide-href-css.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

USAGE ADV-010 says no document loads `style.css`, which is true: only the guide refers to it.

Every epubveri finding here is in its default output, except USAGE ADV-010, which is an `--advisory` finding.

## Build

`OEBPS/style.css` (`text/css`, `p { margin: 0; }`) is added to the manifest, and the package document has `<guide><reference type="toc" title="Contents" href="style.css"/></guide>` after the spine: `guide-valid` with the `href` changed.

## History

- 2026-12-19: First version.
