# An EPUB 2 `img` without `alt`

- Book: `img-no-alt.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.3.4/img-no-alt/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#898](https://github.com/veripublica/epub-test-books/issues/898)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has no alt. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. alt is a required attribute. The “should” is about what the text says.

## Question

In `content.xhtml`, an `img` has no `alt`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section2.3.4`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.3.4):

> The required alt attribute should contain a brief and informative textual description of the image.

## Expected result

Invalid. `alt` is a required attribute. The “should” is about what the text says.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i img-no-alt.epub -u --advisory` | ERROR RSC-005; INVALID | `img-no-alt.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck img-no-alt.epub -u` | ERROR RSC-005; INVALID | `img-no-alt.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` shows `image.jpg`, a generated 8×8 gray JPEG, with an `img` that has only `src`.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
