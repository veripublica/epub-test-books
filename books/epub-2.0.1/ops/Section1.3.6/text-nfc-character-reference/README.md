# EPUB 2 text with a combining accent written as a character reference (valid)

- Book: `text-nfc-character-reference.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.3.6/text-nfc-character-reference/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the EPUB 2 rules new in its 0.54.0
- Issue: [#751](https://github.com/veripublica/epub-test-books/issues/751)
- Other clauses: OPS 2.0.1 `Section1.4`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml holds Cafe&#x301;, where the accent is a character reference. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The characters in the file are e, &, #, x, 3, 0, 1 and ;, and they are in NFC. The clause does not ask that the text stays in NFC once references are expanded. W3C's 2005 draft of the document it links to has a separate term for that, “include-normalized”.

## Question

`content.xhtml` holds `Cafe&#x301;`, where the accent is a character reference. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section1.3.6`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.6):

> To aid Reading Systems in implementing consistent searching and sorting behavior it is required that Unicode Normalization Form C (NFC) be used (See http://www.w3.org/TR/charmod-norm/).

OPS 2.0.1, [`Section1.4`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4):

> The keywords "must", "must not", "required", "shall", "shall not", "should", "recommended", "may", and "optional" in this document must be interpreted as described in RFC 2119.

## Expected result

Valid. The characters in the file are `e`, `&`, `#`, `x`, `3`, `0`, `1` and `;`, and they are in NFC. The clause does not ask that the text stays in NFC once references are expanded. W3C's 2005 draft of the document it links to has a separate term for that, “include-normalized”.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i text-nfc-character-reference.epub -u --advisory` | no findings; VALID | `text-nfc-character-reference.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck text-nfc-character-reference.epub -u` | no findings; VALID | `text-nfc-character-reference.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds a paragraph with `Cafe&#x301;`.

## History

- 2026-12-03: First version.
