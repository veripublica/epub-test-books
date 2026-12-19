# An `@charset` whose closing `;` is byte 1,024

- Book: `charset-at-1024.epub`, built from the EPUB 3 template
- Built by: `scripts/css-syntax-3/input-byte-stream/charset-at-1024/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1000
- Issue: [#1000](https://github.com/veripublica/epub-test-books/issues/1000)
- Other clauses: Encoding Standard `concept-encoding-get`; EPUB 3.3 `sec-css-req`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css starts with @charset ", 1,002 spaces, iso-8859-1";, then p { margin: 0; }, all ASCII. Its closing ; is byte 1,024. The book is charset-past-1024 with one space fewer. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The sheet is decoded as windows-1252, which is neither UTF-8 nor UTF-16. The declaration takes 10 + 1,002 + 10 + 2 = 1,024 bytes, so the whole sequence lies within the first 1,024 bytes and is recognised. Getting an encoding removes the spaces around the label, and iso-8859-1 is a label of windows-1252. It is the partner of charset-past-1024 (valid, closing ; at byte 1,025): a check with the window off by one byte gets one of the two wrong.

## Question

`style.css` starts with `@charset "`, 1,002 spaces, `iso-8859-1";`, then `p { margin: 0; }`, all ASCII. Its closing `;` is byte 1,024. The book is `charset-past-1024` with one space fewer. Which encoding does a CSS parser decode it with, and does a validator reject the book?

## Clause

CSS Syntax Level 3, [`input-byte-stream`](https://www.w3.org/TR/css-syntax-3/#input-byte-stream) (Candidate Recommendation Draft, 1 October 2026):

> Otherwise, check stylesheet’s byte stream. If the first 1024 bytes of the stream begin with the hex sequence 40 63 68 61 72 73 65 74 20 22 XX* 22 3B where each XX byte is a value between 0₁₆ and 21₁₆ inclusive or a value between 23₁₆ and 7F₁₆ inclusive, then get an encoding from a string formed out of the sequence of XX bytes, interpreted as ASCII.

> If the return value was utf-16be or utf-16le, return utf-8; if it was anything else except failure, return it.

Encoding Standard, [`concept-encoding-get`](https://encoding.spec.whatwg.org/#concept-encoding-get) (Living Standard, 19 October 2026):

> To get an encoding from label (a string):
>
> 1. Remove any leading and trailing ASCII whitespace from label.
> 2. If label is an ASCII case-insensitive match for any of the labels listed in the table below, then return the corresponding encoding; otherwise return failure.

EPUB 3.3, [`sec-css-req`](https://www.w3.org/TR/epub-33/#sec-css-req):

> A CSS style sheet: […] MUST be encoded in UTF-8 or UTF-16 [unicode], with UTF-8 as the RECOMMENDED encoding.

## Expected result

Invalid. The sheet is decoded as windows-1252, which is neither UTF-8 nor UTF-16. The declaration takes 10 + 1,002 + 10 + 2 = 1,024 bytes, so the whole sequence lies within the first 1,024 bytes and is recognised. Getting an encoding removes the spaces around the label, and iso-8859-1 is a label of windows-1252. It is the partner of `charset-past-1024` (valid, closing `;` at byte 1,025): a check with the window off by one byte gets one of the two wrong.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i charset-at-1024.epub -u --advisory` | ERROR CSS-004; INVALID | `charset-at-1024.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck charset-at-1024.epub -u` | no findings; VALID | `charset-at-1024.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`charset-past-1024` with one space fewer: `@charset "`, 1,002 spaces, `iso-8859-1";`, then the rest of the sheet, all ASCII.

## History

- 2026-12-19: First version.
