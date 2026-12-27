# A `refines` path that names no file, `no-such-file.opf`

- Book: `refines-file-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/attrdef-refines/refines-file-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, after milahu's report in [veripublica/epubveri#157](https://github.com/veripublica/epubveri/issues/157)
- Issue: [#1085](https://github.com/veripublica/epub-test-books/issues/1085)
- Other clauses: EPUB 3.3 `attrdef-refines`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, a meta element has refines="no-such-file.opf". The container has no file of that name. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The value has the allowed form, but it parses to OEBPS/no-such-file.opf, and no such file exists in the container. The value also references nothing, as in refines-target-missing (invalid), where the fragment #nope names no element.

## Question

In `package.opf`, a `meta` element has `refines="no-such-file.opf"`. The container has no file of that name. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

EPUB 3.3, [`attrdef-refines`](https://www.w3.org/TR/epub-33/#attrdef-refines):

> EPUB creators MUST use as the value a path-relative-scheme-less-URL string, optionally followed by U+0023 (#) and a URL-fragment string that references the resource or element they are describing.

## Expected result

Invalid. The value has the allowed form, but it parses to `OEBPS/no-such-file.opf`, and no such file exists in the container. The value also references nothing, as in `refines-target-missing` (invalid), where the fragment `#nope` names no element.

`refines-package-document` (valid) names a file that exists.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i refines-file-missing.epub -u --advisory` | ERROR RSC-005; INVALID | `refines-file-missing.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck refines-file-missing.epub -u` | no findings; VALID | `refines-file-missing.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-005 is a path that names no file in the container. epubcheck does not: it reports nothing. It checks a `refines` that is only a fragment (`refines-target-missing`), but not this value.

- **epubcheck: missed.** [w3c/epubcheck#1075](https://github.com/w3c/epubcheck/issues/1075), open, is about the same gap for an ID written without its `#`.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.61.0 gave no finding here and called this book VALID ([veripublica/epubveri#157](https://github.com/veripublica/epubveri/issues/157)). 0.62.0 is the first release with the fix.

## Build

In `OEBPS/package.opf`, `<meta refines="no-such-file.opf" property="schema:alternateName">A test book</meta>` is added to the metadata (`refines_value()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-24: First version.
