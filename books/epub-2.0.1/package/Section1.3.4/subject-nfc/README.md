# An EPUB 2 package document with a composed letter (valid)

- Book: `subject-nfc.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.3.4/subject-nfc/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the EPUB 2 rules new in its 0.54.0
- Issue: [#756](https://github.com/veripublica/epub-test-books/issues/756)
- Other clauses: OPF 2.0.1 `Section1.4`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, a dc:subject holds Caf and U+00E9, the composed letter. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. U+00E9 is the NFC form of the letter. This is the valid twin of subject-not-nfc.

## Question

In `package.opf`, a `dc:subject` holds `Caf` and U+00E9, the composed letter. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section1.3.4`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.3.4):

> To aid Reading Systems in implementing consistent searching and sorting behavior it is required that Unicode Normalization Form C (NFC) be used (See http://www.w3.org/TR/charmod-norm/).

OPF 2.0.1, [`Section1.4`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4):

> The keywords "must", "must not", "required", "shall", "shall not", "should", "recommended", "may", and "optional" in this document must be interpreted as described in RFC 2119.

## Expected result

Valid. U+00E9 is the NFC form of the letter. This is the valid twin of `subject-not-nfc`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i subject-nfc.epub -u --advisory` | no findings; VALID | `subject-nfc.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck subject-nfc.epub -u` | no findings; VALID | `subject-nfc.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/package.opf` has a second `dc:subject`, `Caf` and U+00E9.

## History

- 2026-12-03: First version.
