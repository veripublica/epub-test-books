# An NCX with no DOCTYPE and no `playOrder` (valid)

- Book: `ncx-no-doctype-no-playorder.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.4.1.2/ncx-no-doctype-no-playorder/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #984
- Issue: [#984](https://github.com/veripublica/epub-test-books/issues/984)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

toc.ncx has no DOCTYPE, and its two navPoint elements have no playOrder. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. An NCX without a DOCTYPE may leave playOrder out.

## Question

`toc.ncx` has no DOCTYPE, and its `navPoint` elements have no `playOrder`. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.1.2):

> The NCX file must be a valid XML document conforming to ncx-2005-1.dtd […], with the exception of the playOrder attribute, which is optional in EPUB NCX.

> Any NCX that contains a DOCTYPE that references the canonical NCX DTD must honor that DTD, thus including the playOrder attribute in all locations where it is required. NCX documents that do not contain a DOCTYPE may omit the playOrder attribute.

## Expected result

Valid. Without a DOCTYPE, OPF 2.0.1 lets the NCX leave `playOrder` out, although the DTD declares it `#REQUIRED`. Every other `navPoint` in the library has `playOrder`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i ncx-no-doctype-no-playorder.epub -u --advisory` | no findings; VALID | `ncx-no-doctype-no-playorder.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck ncx-no-doctype-no-playorder.epub -u` | no findings; VALID | `ncx-no-doctype-no-playorder.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `OEBPS/toc.ncx`, the DOCTYPE line is taken out, and `playOrder="1"` and `playOrder="2"` are taken out of the two `navPoint` elements.

## History

- 2026-12-19: First version.
