# A media overlay `body` with a path-absolute `epub:textref`

- Book: `body-textref-absolute.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/media-overlays/sec-smil-body-elem/body-textref-absolute/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1025
- Issue: [#1025](https://github.com/veripublica/epub-test-books/issues/1025)
- Other clauses: EPUB 3.3 `sec-container-iri`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.smil, body gets epub:textref="/OEBPS/content.xhtml". The par that pairs p1 with the audio stays as in the media overlay base. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A value that starts with / is a path-absolute-URL string, not a path-relative one. For the same reason it is not a valid-relative-ocf-URL-with-fragment string, which must be a path-relative-scheme-less-URL string; both rules fail on the one leading slash. It still resolves to content.xhtml, so only the form is wrong. text-src-absolute tests the same leading slash on text src; no set tests it on epub:textref, which a checker reads from a different attribute on a different element.

## Question

In `content.smil`, `body` gets `epub:textref="/OEBPS/content.xhtml"`. The `par` that pairs `p1` with the audio stays as in the media overlay base. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-smil-body-elem`](https://www.w3.org/TR/epub-33/#sec-smil-body-elem):

> Refers to the associated EPUB content document and, optionally, identifies a specific part of it. The value MUST be a path-relative-scheme-less-URL string, optionally followed by U+0023 (#) and a URL-fragment string.

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In the OCF abstract container, any URL string MUST be an absolute-url-with-fragment string or a valid-relative-ocf-URL-with-fragment string.

## Expected result

Invalid. A value that starts with `/` is a path-absolute-URL string, not a path-relative one. For the same reason it is not a valid-relative-ocf-URL-with-fragment string, which must be a path-relative-scheme-less-URL string; both rules fail on the one leading slash. It still resolves to `content.xhtml`, so only the form is wrong. `text-src-absolute` tests the same leading slash on `text` `src`; no set tests it on `epub:textref`, which a checker reads from a different attribute on a different element.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i body-textref-absolute.epub -u --advisory` | ERROR RSC-026; INVALID | `body-textref-absolute.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck body-textref-absolute.epub -u` | ERROR RSC-026; INVALID | `body-textref-absolute.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The media overlay base (`content.smil` pairs `p1` of `content.xhtml` with three seconds of `audio.mp3`; the package gives the overlay's duration and the total, both `0:00:03`), with `epub:textref="/OEBPS/content.xhtml"` on `body`.

## History

- 2026-12-19: First version.
