# An NCX link with a fragment (valid)

- Book: `ncx-src-fragment.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.4.1.2/ncx-src-fragment/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#888](https://github.com/veripublica/epub-test-books/issues/888)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In toc.ncx, a content element has src="content.xhtml#content". The file and the id are both there. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The URI resolves to a fragment of an OPS Content Document, which is what the clause asks for.

## Question

In `toc.ncx`, a `content` element has `src="content.xhtml#content"`. The file and the id are both there. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.1.2):

> The URI specified by the src of the content element for navMap, pageList, and navList elements must resolve to OPS Content Document fragments.

## Expected result

Valid. The URI resolves to a fragment of an OPS Content Document, which is what the clause asks for.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i ncx-src-fragment.epub -u --advisory` | no findings; VALID | `ncx-src-fragment.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck ncx-src-fragment.epub -u` | no findings; VALID | `ncx-src-fragment.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `OEBPS/toc.ncx`, the second `src` becomes `content.xhtml#content`. `content` is the id of the `div` in the template's `content.xhtml`.

## History

- 2026-12-03: First version.
