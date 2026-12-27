# A guide `reference` whose `type` is not a listed value and does not begin with `other.`

- Book: `guide-type-unlisted.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.6/guide-type-unlisted/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1028
- Issue: [#1028](https://github.com/veripublica/epub-test-books/issues/1028)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The package document's guide holds \<reference type="intro" title="Contents" href="content.xhtml"/>. The book is guide-valid with type="toc" changed to type="intro". Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. intro is not in the list of type values, so it must begin with other., and it does not. The specification's own example writes it other.intro.

## Question

The package document's `guide` holds `<reference type="intro" title="Contents" href="content.xhtml"/>`. The book is `guide-valid` with `type="toc"` changed to `type="intro"`. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.6`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.6):

> The values for the type attributes must be selected from the list defined below when applicable. Other types may be used when none of the predefined types are applicable; their names must begin with the string `other.`.

## Expected result

Invalid. `intro` is not in the list of `type` values, so it must begin with `other.`, and it does not. The specification's own example writes it `other.intro`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i guide-type-unlisted.epub -u --advisory` | ERROR SPEC-015; INVALID | `guide-type-unlisted.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck guide-type-unlisted.epub -u` | no findings; VALID | `guide-type-unlisted.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: SPEC-015 is a guide type that is neither OPF 2.0.1's nor begins with `other.`. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.59.0 gave no finding here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

`guide-valid` with `type="toc"` changed to `type="intro"`: the package document has `<guide><reference type="intro" title="Contents" href="content.xhtml"/></guide>` after the spine.

## History

- 2026-12-19: First version.
