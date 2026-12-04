# EPUB 2 text with a combining mark that NFC keeps (valid)

- Book: `text-nfc-no-composed-letter.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.3.6/text-nfc-no-composed-letter/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the EPUB 2 rules new in its 0.54.0
- Issue: [#750](https://github.com/veripublica/epub-test-books/issues/750)
- Other clauses: OPS 2.0.1 `Section1.4`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml holds q and U+030C COMBINING CARON, two characters that Unicode has no single character for. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. NFC composes only where a composed character exists. This text is already in NFC, so a combining mark alone is no defect.

## Question

`content.xhtml` holds `q` and U+030C COMBINING CARON, two characters that Unicode has no single character for. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section1.3.6`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.6):

> To aid Reading Systems in implementing consistent searching and sorting behavior it is required that Unicode Normalization Form C (NFC) be used (See http://www.w3.org/TR/charmod-norm/).

OPS 2.0.1, [`Section1.4`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4):

> The keywords "must", "must not", "required", "shall", "shall not", "should", "recommended", "may", and "optional" in this document must be interpreted as described in RFC 2119.

## Expected result

Valid. NFC composes only where a composed character exists. This text is already in NFC, so a combining mark alone is no defect.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i text-nfc-no-composed-letter.epub -u --advisory` | no findings; VALID | `text-nfc-no-composed-letter.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck text-nfc-no-composed-letter.epub -u` | no findings; VALID | `text-nfc-no-composed-letter.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds a paragraph with `q` and U+030C.

## History

- 2026-12-03: First version.
