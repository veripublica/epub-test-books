# An NCX declared as `application/xhtml+xml`

- Book: `ncx-declared-xhtml.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.4.1.2/ncx-declared-xhtml/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#927](https://github.com/veripublica/epub-test-books/issues/927)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The manifest item for toc.ncx, which the spine's toc names, has the media type application/xhtml+xml. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The NCX's manifest item must have the media type application/x-dtbncx+xml. Here the file is a real NCX, with the NCX DOCTYPE, and the spine's toc names its item, but the item says application/xhtml+xml. A toc that names an XHTML document is a different defect: see epub-2.0.1/package/Section2.4.1.2/toc-not-ncx.

## Question

The manifest item for `toc.ncx`, which the spine's `toc` names, has the media type `application/xhtml+xml`. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.1.2):

> Like all other Publication components, the NCX must be included as an item in the manifest (with media-type of application/x-dtbncx+xml).

## Expected result

Invalid. The NCX's manifest item must have the media type `application/x-dtbncx+xml`. Here the file is a real NCX, with the NCX DOCTYPE, and the spine's `toc` names its item, but the item says `application/xhtml+xml`. A `toc` that names an XHTML document is a different defect: see `epub-2.0.1/package/Section2.4.1.2/toc-not-ncx`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.56.0 | `epubveri -i ncx-declared-xhtml.epub -u --advisory` | ERROR OPF-050, ERROR HTM-004, ERROR RSC-005; INVALID | `ncx-declared-xhtml.epubveri-0.56.0.txt` |
| epubcheck 5.4.0 | `epubcheck ncx-declared-xhtml.epub -u` | ERROR OPF-050, ERROR CHK-008; INVALID | `ncx-declared-xhtml.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report different messages but reach the same verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template, with the `ncx` item in `package.opf` changed to `media-type="application/xhtml+xml"`. `toc.ncx` itself is the template's, with its NCX DOCTYPE.

## History

- 2026-12-08: First version.
