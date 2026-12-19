# An `img` of a JPEG whose file name has no extension (valid)

- Book: `img-no-extension.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.3.4/img-no-extension/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#744](https://github.com/veripublica/epub-test-books/issues/744)
- Other clauses: OPF 2.0.1 `Section2.3`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml shows a JPEG named image, with no extension. The manifest gives it as image/jpeg. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The manifest's media-type says what the file is, and the file is a sound JPEG. EPUB 2.0.1 has no rule on the extension of an image.

## Question

`content.xhtml` shows a JPEG named `image`, with no extension. The manifest gives it as `image/jpeg`. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section2.3.4`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.3.4):

> The required URI attribute, src, is used to reference the image resource, which must be listed in the Manifest.

OPF 2.0.1, [`Section2.3`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3):

> Each item element contained within a manifest element must have the attributes id, href (a URI; if relative, the URI is interpreted as relative to the OPF Package Document file containing the reference), and media-type (specifying the item’s MIME media type).

## Expected result

Valid. The manifest's `media-type` says what the file is, and the file is a sound JPEG. EPUB 2.0.1 has no rule on the extension of an image.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i img-no-extension.epub -u --advisory` | WARNING PKG-022; VALID | `img-no-extension.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck img-no-extension.epub -u` | ERROR PKG-021; INVALID | `img-no-extension.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports the sound image as corrupted (PKG-021).

- **epubcheck: wrong error.** [w3c/epubcheck#1793](https://github.com/w3c/epubcheck/issues/1793).

WARNING PKG-022 from epubveri says the file name has no extension. It does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/image` (a generated 8×8 gray JPEG) is added to the manifest as `image/jpeg`, and `content.xhtml` holds `<img src="image" alt="A small gray square."/>`.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
