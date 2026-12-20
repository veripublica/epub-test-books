# An out-of-line XML island with no `required-namespace`

- Book: `island-no-required-namespace.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.3.1.2/island-no-required-namespace/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed, wrong error; epubcheck: missed, wrong error
- Asked for by: paskal, in #1033
- Issue: [#1033](https://github.com/veripublica/epub-test-books/issues/1033)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book of island-fallback-style (note.xml in the spine, with an internal DTD subset that declares its element and that element's xmlns attribute, and fallback-style set to the ID of note.css's manifest item), with required-namespace removed from the island's manifest item. The island still declares its namespace in the document. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The item is an Out-Of-Line XML Island (an XML document whose media type is neither application/xhtml+xml, application/x-dtbook+xml nor text/x-oeb1-document), so its manifest item must carry required-namespace. The fallback half of the sentence is met. The library's case-no-required-namespace covers the attribute on ops:case (OPS 2.0.1 Section 2.6.3.1.2.1), not on a manifest item.

## Question

The book of `island-fallback-style` (`note.xml` in the spine, with an internal DTD subset that declares its element and that element's `xmlns` attribute, and `fallback-style` set to the ID of `note.css`'s manifest item), with `required-namespace` removed from the island's manifest item. The island still declares its namespace in the document. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.3.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3.1.2):

> The namespace of an Out-Of-Line XML Island item must be specified with the required-namespace attribute and its fallback must be identified with either a fallback attribute pointing to another item or by providing CSS styling that can be used to render the island via the fallback-style attribute.

## Expected result

Invalid. The item is an Out-Of-Line XML Island (an XML document whose media type is neither `application/xhtml+xml`, `application/x-dtbook+xml` nor `text/x-oeb1-document`), so its manifest item must carry `required-namespace`. The fallback half of the sentence is met. The library's `case-no-required-namespace` covers the attribute on `ops:case` (OPS 2.0.1 Section 2.6.3.1.2.1), not on a manifest item.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i island-no-required-namespace.epub -u --advisory` | ERROR OPF-043, USAGE ADV-003; INVALID | `island-no-required-namespace.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck island-no-required-namespace.epub -u` | ERROR OPF-043; INVALID | `island-no-required-namespace.epubcheck-5.4.0.txt` |

Both call the book invalid, but for the wrong reason. Neither reports the defect the book tests, the missing `required-namespace`. The only error each gives is OPF-043, a spine item with no fallback, the same message both give for the valid twin `island-fallback-style`, where it is marked wrong error: the island has `fallback-style`, the fallback OPF 2.0.1 Section 2.3.1.2 allows.

- **epubveri: missed, wrong error.** No upstream issue.
- **epubcheck: missed, wrong error.** No upstream issue.

USAGE ADV-003 says no vocabulary the document can use has a `note` element. It reads `note.css` as if it applied to XHTML; it is the `fallback-style` of `note.xml`, whose element it styles. It is an advice and does not change the verdict.

Every epubveri finding here is in its default output, except USAGE ADV-003, which is an `--advisory` finding.

## Build

`island-fallback-style` with `required-namespace` removed from the manifest item of `note.xml` (`island_book()` in `scripts/lib/opsvariants.py`).

## History

- 2026-12-19: First version.
- 2026-12-20: Marked missed and wrong error for both verifiers: each rejects the book only with OPF-043, the error marked wrong in `island-fallback-style`, and neither reports the missing `required-namespace` (#1043, reported by paskal). The expected result is unchanged.
