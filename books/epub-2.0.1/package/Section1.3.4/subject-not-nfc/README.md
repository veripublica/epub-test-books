# An EPUB 2 package document with a decomposed letter

- Book: `subject-not-nfc.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.3.4/subject-not-nfc/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the EPUB 2 rules new in its 0.54.0
- Issue: [#755](https://github.com/veripublica/epub-test-books/issues/755)
- Other clauses: OPF 2.0.1 `Section1.4`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, a dc:subject holds Cafe and U+0301 COMBINING ACUTE ACCENT. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. “Required” is the specification's key word for MUST, and the text of the document is what the requirement is about. In NFC these two characters are one, U+00E9.

## Question

In `package.opf`, a `dc:subject` holds `Cafe` and U+0301 COMBINING ACUTE ACCENT. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section1.3.4`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.3.4):

> To aid Reading Systems in implementing consistent searching and sorting behavior it is required that Unicode Normalization Form C (NFC) be used (See http://www.w3.org/TR/charmod-norm/).

OPF 2.0.1, [`Section1.4`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4):

> The keywords "must", "must not", "required", "shall", "shall not", "should", "recommended", "may", and "optional" in this document must be interpreted as described in RFC 2119.

## Expected result

Invalid. “Required” is the specification's key word for MUST, and the text of the document is what the requirement is about. In NFC these two characters are one, U+00E9.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i subject-not-nfc.epub -u --advisory` | ERROR SPEC-009; INVALID | `subject-not-nfc.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck subject-not-nfc.epub -u` | no findings; VALID | `subject-not-nfc.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/package.opf` has a second `dc:subject`, `Cafe` and U+0301.

## History

- 2026-12-03: First version.
