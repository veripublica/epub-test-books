# A contributor role that is not a MARC code

- Book: `contributor-role-not-marc.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.2.6/contributor-role-not-marc/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, for places where it still follows epubcheck instead of the specification
- Issue: [#1101](https://github.com/veripublica/epub-test-books/issues/1101)
- Other clauses: OPF 2.0.1 `Section1.4.1.2`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

A dc:contributor has opf:role="contrib", which is neither a MARC code nor an oth. value. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A value that is not a MARC code must begin with oth., for a contributor as for a creator.

## Question

A `dc:contributor` has `opf:role="contrib"`, which is neither a MARC code nor an `oth.` value. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.2.6`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.2.6):

> When roles are specified, the 3-character registered MARC values must be used when applicable. Although that list is extensive, other values may be added if a desired role is not covered by those predefined values. Such values must begin with oth., and shall be considered subdivisions of the other relator code.

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> any extended values specified for the Dublin Core creator and contributor elements' OPF role attribute must be taken from the registered MARC Relator Code list or must begin with oth.

## Expected result

Invalid. A value that is not a MARC code must begin with `oth.`, for a contributor as for a creator.

`role-not-marc` (invalid) is the same fault on a `dc:creator`. The valid twin is `contributor-role-oth`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i contributor-role-not-marc.epub -u --advisory` | no findings; VALID | `contributor-role-not-marc.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck contributor-role-not-marc.epub -u` | no findings; VALID | `contributor-role-not-marc.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report nothing.

- **epubveri: missed.** No issue; its maintainers asked for this book.
- **epubcheck: missed.** No upstream issue.

## Build

In `OEBPS/package.opf`, `<dc:contributor opf:role="contrib">A Helper</dc:contributor>` is added after `dc:publisher`.

## History

- 2026-12-27: First version.
