# EPUB 2 text with U+2329 and U+232A angle brackets

- Book: `text-angle-brackets-not-nfc.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.3.6/text-angle-brackets-not-nfc/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the EPUB 2 rules new in its 0.54.0
- Issue: [#753](https://github.com/veripublica/epub-test-books/issues/753)
- Other clauses: OPS 2.0.1 `Section1.4`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml holds a word between U+2329 and U+232A, the old angle brackets. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. “Required” is the specification's key word for MUST, and the text of the document is what the requirement is about. NFC replaces U+2329 and U+232A with U+3008 and U+3009, so a text that holds them is not in NFC. No combining mark is involved.

## Question

`content.xhtml` holds a word between U+2329 and U+232A, the old angle brackets. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.3.6`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.6):

> To aid Reading Systems in implementing consistent searching and sorting behavior it is required that Unicode Normalization Form C (NFC) be used (See http://www.w3.org/TR/charmod-norm/).

OPS 2.0.1, [`Section1.4`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4):

> The keywords "must", "must not", "required", "shall", "shall not", "should", "recommended", "may", and "optional" in this document must be interpreted as described in RFC 2119.

## Expected result

Invalid. “Required” is the specification's key word for MUST, and the text of the document is what the requirement is about. NFC replaces U+2329 and U+232A with U+3008 and U+3009, so a text that holds them is not in NFC. No combining mark is involved.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i text-angle-brackets-not-nfc.epub -u --advisory` | ERROR SPEC-009; INVALID | `text-angle-brackets-not-nfc.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck text-angle-brackets-not-nfc.epub -u` | no findings; VALID | `text-angle-brackets-not-nfc.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds a paragraph with a word between U+2329 and U+232A.

## History

- 2026-12-03: First version.
