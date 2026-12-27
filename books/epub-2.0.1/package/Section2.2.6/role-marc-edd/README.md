# A creator role added to the MARC list in 2023, `edd` (valid)

- Book: `role-marc-edd.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.2.6/role-marc-edd/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, after it found that its own list lacked the newer codes
- Issue: [#1116](https://github.com/veripublica/epub-test-books/issues/1116)
- Other clauses: OPF 2.0.1 `Section1.4.1.2`, `Section2.2.2`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

A dc:creator has opf:role="edd", the MARC code for an editorial director. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. edd is in the registered MARC list, which OPF 2.0.1 names as the list of values. It is a newer code, so a tool with an old copy of the list may not know it.

## Question

A `dc:creator` has `opf:role="edd"`, a code the MARC list gained in 2023. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.2.6`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.2.6):

> The normative list of values used for the role attribute is defined by the MARC relator code list (http://www.loc.gov/marc/relators/). When roles are specified, the 3-character registered MARC values must be used when applicable.

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> any extended values specified for the Dublin Core creator and contributor elements' OPF role attribute must be taken from the registered MARC Relator Code list or must begin with oth.

OPF 2.0.1, [`Section2.2.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.2.2):

> The set of values for role are identical to those defined in Section 2.2.6 for the contributor element.

## Expected result

Valid. `edd` is in the registered MARC list, which OPF 2.0.1 names as the list of values. It is a newer code, so a tool with an old copy of the list may not know it.

The Library of Congress lists it as "editorial director [edd]" in the [MARC relator terms](https://www.loc.gov/marc/relators/relaterm.html), and its [own record](https://id.loc.gov/vocabulary/relators/edd) of the code was created on 2023-07-31. OPF 2.0.1 points to the list itself and copies only some codes "as examples", so a code added after 2010 counts too. [w3c/epubcheck#1521](https://github.com/w3c/epubcheck/issues/1521) read it the same way for `edc`, a code added in 2013: "It's valid but it wasn't added until 2013".

This is the valid twin of `role-not-marc`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-marc-edd.epub -u --advisory` | no findings; VALID | `role-marc-edd.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-marc-edd.epub -u` | ERROR OPF-052; INVALID | `role-marc-edd.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: it reports nothing. epubcheck does not: it says that `edd` is not a valid role (OPF-052).

- **epubcheck: wrong error.** No upstream issue for this code. Its list was last brought up to date for [w3c/epubcheck#1521](https://github.com/w3c/epubcheck/issues/1521), closed on 7 July 2023, before `edd` was added.

epubcheck does not check the role of a `dc:contributor` (`contributor-role-not-marc`), so the book uses `dc:creator`.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.62.0 reported OPF-052 here and called this book INVALID. 0.63.0 is the first release with the fix.

## Build

In `OEBPS/package.opf`, `dc:creator` gets `opf:role="edd"`.

## History

- 2026-12-27: First version.
