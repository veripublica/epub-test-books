# A `refines` that names the package document itself, `package.opf` (valid)

- Book: `refines-package-document.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/attrdef-refines/refines-package-document/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after milahu's report in [veripublica/epubveri#157](https://github.com/veripublica/epubveri/issues/157)
- Issue: [#1089](https://github.com/veripublica/epub-test-books/issues/1089)
- Other clauses: EPUB 3.3 `sec-container-iri`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, a meta element has refines="package.opf", the path of the package document it stands in. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. package.opf is a path-relative-scheme-less-URL string, and it names a file in the container. The SHOULD asks for the ID of the resource's manifest entry, and the package document has no manifest entry, so there is no ID to name and nothing to warn about.

## Question

In `package.opf`, a `meta` element has `refines="package.opf"`, the path of the package document it stands in. Does a validator accept it?

## Clause

EPUB 3.3, [`attrdef-refines`](https://www.w3.org/TR/epub-33/#attrdef-refines):

> EPUB creators MUST use as the value a path-relative-scheme-less-URL string, optionally followed by U+0023 (#) and a URL-fragment string that references the resource or element they are describing.

> When creating expressions about a publication resource, the refines attribute SHOULD specify a fragment identifier that references the ID [xml] of the resource's manifest entry.

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

## Expected result

Valid. `package.opf` is a path-relative-scheme-less-URL string, and it names a file in the container. The SHOULD asks for the ID of the resource's manifest entry, and the package document has no manifest entry, so there is no ID to name and nothing to warn about.

A checker that looks for the path in the manifest, not in the container, would reject this book. `refines-path-no-fragment` (valid) names a content document, which has a manifest entry, so there the SHOULD applies.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i refines-package-document.epub -u --advisory` | no findings; VALID | `refines-package-document.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck refines-package-document.epub -u` | no findings; VALID | `refines-package-document.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

In `OEBPS/package.opf`, `<meta refines="package.opf" property="schema:alternateName">A test book</meta>` is added to the metadata (`refines_value()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-24: First version.
