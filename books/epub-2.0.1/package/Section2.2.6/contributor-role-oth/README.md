# A contributor role that begins with `oth.` (valid)

- Book: `contributor-role-oth.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.2.6/contributor-role-oth/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for places where it still follows epubcheck instead of the specification
- Issue: [#1102](https://github.com/veripublica/epub-test-books/issues/1102)
- Other clauses: OPF 2.0.1 `Section1.4.1.2`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

A dc:contributor has opf:role="oth.preparer", a role that is not in the MARC list. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. A role that the MARC list does not cover may be added when it begins with oth., in lower case.

## Question

A `dc:contributor` has `opf:role="oth.preparer"`, a role that is not in the MARC list. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.2.6`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.2.6):

> When roles are specified, the 3-character registered MARC values must be used when applicable. Although that list is extensive, other values may be added if a desired role is not covered by those predefined values. Such values must begin with oth., and shall be considered subdivisions of the other relator code.

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> any extended values specified for the Dublin Core creator and contributor elements' OPF role attribute must be taken from the registered MARC Relator Code list or must begin with oth.

## Expected result

Valid. A role that the MARC list does not cover may be added when it begins with `oth.`, in lower case.

This is the valid twin of `contributor-role-not-marc`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i contributor-role-oth.epub -u --advisory` | no findings; VALID | `contributor-role-oth.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck contributor-role-oth.epub -u` | no findings; VALID | `contributor-role-oth.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

## Build

In `OEBPS/package.opf`, `<dc:contributor opf:role="oth.preparer">A Helper</dc:contributor>` is added after `dc:publisher`.

## History

- 2026-12-27: First version.
