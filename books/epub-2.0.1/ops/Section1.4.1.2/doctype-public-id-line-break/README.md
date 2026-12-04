# The XHTML 1.1 public identifier with a line break in it (valid)

- Book: `doctype-public-id-line-break.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/doctype-public-id-line-break/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#733](https://github.com/veripublica/epub-test-books/issues/733)
- Other clauses: XML 1.0 `sec-external-ent`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In the DOCTYPE of content.xhtml, the public identifier has a line break and two spaces where the DTD's own has one space. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. White space in a public identifier is normalized before it is compared. After that, the identifier is -//W3C//DTD XHTML 1.1//EN.

## Question

In the `DOCTYPE` of `content.xhtml`, the public identifier has a line break and two spaces where the DTD's own has one space. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a valid XML document according to the NVDL schema interaction provided in Appendix A; and

XML 1.0, Fifth Edition, [`sec-external-ent`](https://www.w3.org/TR/xml/#sec-external-ent) (4.2.2 External Entities):

> Before a match is attempted, all strings of white space in the public identifier MUST be normalized to single space characters (#x20), and leading and trailing white space MUST be removed.

## Expected result

Valid. White space in a public identifier is normalized before it is compared. After that, the identifier is `-//W3C//DTD XHTML 1.1//EN`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i doctype-public-id-line-break.epub -u --advisory` | no findings; VALID | `doctype-public-id-line-break.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck doctype-public-id-line-break.epub -u` | no findings; VALID | `doctype-public-id-line-break.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, the public identifier is `-//W3C//DTD XHTML`, a line break, two spaces, and `1.1//EN`.

## History

- 2026-12-03: First version.
