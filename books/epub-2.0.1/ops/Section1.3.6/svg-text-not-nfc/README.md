# An EPUB 2 SVG file with a decomposed letter in its title

- Book: `svg-text-not-nfc.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.3.6/svg-text-not-nfc/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the EPUB 2 rules new in its 0.54.0
- Issue: [#754](https://github.com/veripublica/epub-test-books/issues/754)
- Other clauses: OPS 2.0.1 `Section1.4`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In image.svg, the title element holds Cafe and U+0301 COMBINING ACUTE ACCENT. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. “Required” is the specification's key word for MUST, and the text of the document is what the requirement is about. An SVG file is one of the publication's XML documents, and the section speaks of publications as a whole.

## Question

In `image.svg`, the `title` element holds `Cafe` and U+0301 COMBINING ACUTE ACCENT. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.3.6`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.6):

> To aid Reading Systems in implementing consistent searching and sorting behavior it is required that Unicode Normalization Form C (NFC) be used (See http://www.w3.org/TR/charmod-norm/).

OPS 2.0.1, [`Section1.4`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4):

> The keywords "must", "must not", "required", "shall", "shall not", "should", "recommended", "may", and "optional" in this document must be interpreted as described in RFC 2119.

## Expected result

Invalid. “Required” is the specification's key word for MUST, and the text of the document is what the requirement is about. An SVG file is one of the publication's XML documents, and the section speaks of publications as a whole.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i svg-text-not-nfc.epub -u --advisory` | ERROR SPEC-009; INVALID | `svg-text-not-nfc.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-text-not-nfc.epub -u` | no findings; VALID | `svg-text-not-nfc.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`image.svg` is added to the manifest and shown in `content.xhtml`. Its `title` is `Cafe` and U+0301.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
