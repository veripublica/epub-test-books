# An EPUB 2 attribute value with a decomposed letter

- Book: `attribute-not-nfc.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.3.6/attribute-not-nfc/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the EPUB 2 rules new in its 0.54.0
- Issue: [#752](https://github.com/veripublica/epub-test-books/issues/752)
- Other clauses: OPS 2.0.1 `Section1.4`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, the title attribute of a paragraph holds Cafe and U+0301 COMBINING ACUTE ACCENT. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. “Required” is the specification's key word for MUST, and the text of the document is what the requirement is about. An attribute value is text too, and reading systems may search it.

## Question

In `content.xhtml`, the `title` attribute of a paragraph holds `Cafe` and U+0301 COMBINING ACUTE ACCENT. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.3.6`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.6):

> To aid Reading Systems in implementing consistent searching and sorting behavior it is required that Unicode Normalization Form C (NFC) be used (See http://www.w3.org/TR/charmod-norm/).

OPS 2.0.1, [`Section1.4`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4):

> The keywords "must", "must not", "required", "shall", "shall not", "should", "recommended", "may", and "optional" in this document must be interpreted as described in RFC 2119.

## Expected result

Invalid. “Required” is the specification's key word for MUST, and the text of the document is what the requirement is about. An attribute value is text too, and reading systems may search it.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i attribute-not-nfc.epub -u --advisory` | ERROR SPEC-009; INVALID | `attribute-not-nfc.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck attribute-not-nfc.epub -u` | no findings; VALID | `attribute-not-nfc.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds a paragraph whose `title` is `Cafe` and U+0301.

## History

- 2026-12-03: First version.
