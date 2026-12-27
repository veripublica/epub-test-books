# A `refines` path that starts with `/`

- Book: `refines-path-absolute.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/attrdef-refines/refines-path-absolute/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, after milahu's report in [veripublica/epubveri#157](https://github.com/veripublica/epubveri/issues/157)
- Issue: [#1086](https://github.com/veripublica/epub-test-books/issues/1086)
- Other clauses: EPUB 3.3 `attrdef-refines`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, a meta element has refines="/OEBPS/package.opf". The file it is meant to name, the package document, exists. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A value that starts with / is a path-absolute-URL string in the URL Standard, not a path-relative-scheme-less-URL string. The note in sec-container-iri names the case: "relative URL strings starting with a / (U+002F) (for example, /EPUB/content.xhtml) are disallowed". That the file exists changes nothing.

## Question

In `package.opf`, a `meta` element has `refines="/OEBPS/package.opf"`. The file it is meant to name, the package document, exists. Does a validator reject it?

## Clause

EPUB 3.3, [`attrdef-refines`](https://www.w3.org/TR/epub-33/#attrdef-refines):

> EPUB creators MUST use as the value a path-relative-scheme-less-URL string, optionally followed by U+0023 (#) and a URL-fragment string that references the resource or element they are describing.

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In the OCF abstract container, any URL string MUST be an absolute-url-with-fragment string or a valid-relative-ocf-URL-with-fragment string.

## Expected result

Invalid. A value that starts with `/` is a path-absolute-URL string in the URL Standard, not a path-relative-scheme-less-URL string. The note in `sec-container-iri` names the case: "relative URL strings starting with a / (U+002F) (for example, /EPUB/content.xhtml) are disallowed". That the file exists changes nothing.

`refines-package-document` (valid) names the same file as `package.opf`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i refines-path-absolute.epub -u --advisory` | ERROR RSC-005; INVALID | `refines-path-absolute.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck refines-path-absolute.epub -u` | no findings; VALID | `refines-path-absolute.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-005 is a value that starts with `/`. epubcheck does not: it reports nothing. It checks a `refines` that is only a fragment (`refines-target-missing`), but not this value.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.61.0 gave no finding here and called this book VALID ([veripublica/epubveri#157](https://github.com/veripublica/epubveri/issues/157)). 0.62.0 is the first release with the fix.

## Build

In `OEBPS/package.opf`, `<meta refines="/OEBPS/package.opf" property="schema:alternateName">A test book</meta>` is added to the metadata (`refines_value()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-24: First version.
