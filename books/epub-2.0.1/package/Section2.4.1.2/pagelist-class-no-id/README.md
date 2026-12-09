# An NCX `pageList` with `class` and no `id` (valid)

- Book: `pagelist-class-no-id.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.4.1.2/pagelist-class-no-id/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#886](https://github.com/veripublica/epub-test-books/issues/886)
- Other clauses: XML 1.0 `attdecls`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In toc.ncx, a pageList has class="pages" and no id. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The [NCX 2005-1 DTD](https://www.daisy.org/z3986/2005/ncx-2005-1.dtd) declares both attributes of pageList, each on its own: id ID #IMPLIED and class CDATA #IMPLIED. #IMPLIED means that the attribute may be left out, so class does not ask for id.

## Question

In `toc.ncx`, a `pageList` has `class="pages"` and no `id`. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.1.2):

> The NCX file must be a valid XML document conforming to ncx-2005-1.dtd

XML 1.0, Fifth Edition, [`attdecls`](https://www.w3.org/TR/xml/#attdecls) (3.3 Attribute-List Declarations):

> #IMPLIED that no default value is provided.

## Expected result

Valid. The [NCX 2005-1 DTD](https://www.daisy.org/z3986/2005/ncx-2005-1.dtd) declares both attributes of `pageList`, each on its own: `id ID #IMPLIED` and `class CDATA #IMPLIED`. `#IMPLIED` means that the attribute may be left out, so `class` does not ask for `id`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i pagelist-class-no-id.epub -u --advisory` | no findings; VALID | `pagelist-class-no-id.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck pagelist-class-no-id.epub -u` | ERROR RSC-005; INVALID | `pagelist-class-no-id.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/toc.ncx` gets a `pageList class="pages"` with one `pageTarget`, which points at `content.xhtml` like the second `navPoint` and has the same `playOrder`. `dtb:totalPageCount` and `dtb:maxPageNumber` become 1.

## History

- 2026-12-03: First version.
