# An out-of-line XML island in the spine with only `fallback-style`

- Book: `island-fallback-style.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.3.1.2/island-fallback-style/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: paskal, in #1032
- Issue: [#1032](https://github.com/veripublica/epub-test-books/issues/1032)
- Other clauses: OPF 2.0.1 `Section2.4`, `Section2.4.3`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The EPUB 2 template gains note.xml, a small XML document in its own namespace (https://example.org/ns/note) with an internal DTD subset that declares its one element and that element's xmlns attribute, so it is valid against its own schema. Its manifest item has a +xml media type that is not an OPS one, required-namespace="https://example.org/ns/note" and fallback-style pointing to the item of note.css, a stylesheet with a rule for the island's element. It has no fallback. The island is in the spine after content.xhtml. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The island names its namespace, and fallback-style is one of the two allowed fallbacks. With that fallback the island is an OPS Content Document, and Section 2.4.3 lets it stand in the spine. The library's fallback sets (foreign-with-fallback, itemref-fallback-chain and the rest) all use fallback, and no book has fallback-style or a manifest required-namespace.

## Question

The EPUB 2 template gains `note.xml`, a small XML document in its own namespace (`https://example.org/ns/note`) with an internal DTD subset that declares its one element and that element's `xmlns` attribute, so it is valid against its own schema. Its manifest item has a `+xml` media type that is not an OPS one, `required-namespace="https://example.org/ns/note"` and `fallback-style` pointing to the item of `note.css`, a stylesheet with a rule for the island's element. It has no `fallback`. The island is in the spine after `content.xhtml`. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.3.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3.1.2):

> The namespace of an Out-Of-Line XML Island item must be specified with the required-namespace attribute and its fallback must be identified with either a fallback attribute pointing to another item or by providing CSS styling that can be used to render the island via the fallback-style attribute.

OPF 2.0.1, [`Section2.4`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4):

> An OPS Content Document must be of one of the following media types: application/xhtml+xml, application/x-dtbook+xml, the deprecated text/x-oeb1-document, and Out-Of-Line XML Island (with required fallback.)

OPF 2.0.1, [`Section2.4.3`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.3):

> XML Islands may be referenced from the spine.

## Expected result

Valid. The island names its namespace, and `fallback-style` is one of the two allowed fallbacks. With that fallback the island is an OPS Content Document, and Section 2.4.3 lets it stand in the spine. The library's fallback sets (`foreign-with-fallback`, `itemref-fallback-chain` and the rest) all use `fallback`, and no book has `fallback-style` or a manifest `required-namespace`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i island-fallback-style.epub -u --advisory` | ERROR OPF-043, USAGE ADV-003; INVALID | `island-fallback-style.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck island-fallback-style.epub -u` | ERROR OPF-043; INVALID | `island-fallback-style.epubcheck-5.4.0.txt` |

Neither agrees with the expected result. epubveri: both report OPF-043, a spine item with no fallback. Neither counts `fallback-style` as the fallback OPF 2.0.1 Section 2.3.1.2 allows.

- **epubveri: wrong error.** No upstream issue.
- **epubcheck: wrong error.** No upstream issue.

USAGE ADV-003 says no vocabulary the document can use has a `note` element. It reads `note.css` as if it applied to XHTML; it is the `fallback-style` of `note.xml`, whose element it styles. It is an advice and does not change the verdict.

Every epubveri finding here is in its default output, except USAGE ADV-003, which is an `--advisory` finding.

## Build

`OEBPS/note.xml` holds `<note xmlns="https://example.org/ns/note">A note.</note>`, with an internal DTD subset that declares `note` and its `xmlns` attribute. Its manifest item has `media-type="application/vnd.epub-test-books.note+xml"`, `required-namespace="https://example.org/ns/note"` and `fallback-style="notecss"`, the item of `note.css` (`note { display: block; margin: 1em; }`). It is in the spine after `content.xhtml` (`island_book()` in `scripts/lib/opsvariants.py`).

## History

- 2026-12-19: First version.
