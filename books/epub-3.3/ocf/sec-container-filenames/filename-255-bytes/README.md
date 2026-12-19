# A file name of 255 bytes

- Book: `filename-255-bytes.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-filenames/filename-255-bytes/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1024
- Issue: [#1024](https://github.com/veripublica/epub-test-books/issues/1024)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

OEBPS/content.xhtml is renamed to a name of 255 bytes (249 as and .xhtml), and the manifest and the navigation document point to it. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The name is exactly 255 bytes, the most allowed. It is the EPUB 3 counterpart of books/epub-2.0.1/ocf/Section3.3/filename-255-bytes and the valid twin of books/epub-3.3/ocf/sec-container-filenames/filename-256-bytes, one byte shorter. A check written as "255 or more" passes filename-256-bytes and fails this book.

## Question

`OEBPS/content.xhtml` is renamed to a name of 255 bytes (249 `a`s and `.xhtml`), and the manifest and the navigation document point to it. Does a validator accept the book?

## Clause

EPUB 3.3, [`sec-container-filenames`](https://www.w3.org/TR/epub-33/#sec-container-filenames):

> File names MUST NOT exceed 255 bytes.

## Expected result

Valid. The name is exactly 255 bytes, the most allowed. It is the EPUB 3 counterpart of `books/epub-2.0.1/ocf/Section3.3/filename-255-bytes` and the valid twin of `books/epub-3.3/ocf/sec-container-filenames/filename-256-bytes`, one byte shorter. A check written as "255 or more" passes `filename-256-bytes` and fails this book.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i filename-255-bytes.epub -u --advisory` | no findings; VALID | `filename-255-bytes.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck filename-255-bytes.epub -u` | no findings; VALID | `filename-255-bytes.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/content.xhtml` is renamed to 249 `a`s and `.xhtml`, a name of 255 bytes, and the manifest and the navigation document point to it (`filename_255_bytes()` in `scripts/lib/ocfvariants.py`).

## History

- 2026-12-19: First version.
