# An EPUB 2 document with `--` in a comment

- Book: `comment-double-hyphen.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/comment-double-hyphen/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#897](https://github.com/veripublica/epub-test-books/issues/897)
- Other clauses: XML 1.0 `sec-comments`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml holds a comment with two hyphens in a row in its text. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A comment may not have -- before its end, so the document is not well-formed.

## Question

`content.xhtml` holds a comment with two hyphens in a row in its text. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a well-formed XML document (as defined by XML 1.0); and

XML 1.0, Fifth Edition, [`sec-comments`](https://www.w3.org/TR/xml/#sec-comments) (2.5 Comments):

> For compatibility, the string " -- " (double-hyphen) MUST NOT occur within comments.

## Expected result

Invalid. A comment may not have `--` before its end, so the document is not well-formed.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i comment-double-hyphen.epub -u --advisory` | FATAL RSC-016; INVALID | `comment-double-hyphen.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck comment-double-hyphen.epub -u` | FATAL RSC-016; INVALID | `comment-double-hyphen.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<!-- One -- two -->` before a paragraph.

## History

- 2026-12-03: First version.
