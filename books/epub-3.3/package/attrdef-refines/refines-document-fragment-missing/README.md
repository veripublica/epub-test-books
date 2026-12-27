# A `refines` whose fragment names no element of a content document, `content.xhtml#nope`

- Book: `refines-document-fragment-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/attrdef-refines/refines-document-fragment-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, after milahu's report in [veripublica/epubveri#157](https://github.com/veripublica/epubveri/issues/157)
- Issue: [#1088](https://github.com/veripublica/epub-test-books/issues/1088)
- Other clauses: EPUB 3.3 `sec-container-iri`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, a meta element has refines="content.xhtml#nope". content.xhtml exists, and it has no element with the ID nope. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The file exists, so the container rule is met. The MUST for refines asks for more: a fragment "that references the resource or element they are describing". #nope references nothing, as in refines-target-missing (invalid), where the element is missing from the package document.

## Question

In `package.opf`, a `meta` element has `refines="content.xhtml#nope"`. `content.xhtml` exists, and it has no element with the ID `nope`. Does a validator reject it?

## Clause

EPUB 3.3, [`attrdef-refines`](https://www.w3.org/TR/epub-33/#attrdef-refines):

> EPUB creators MUST use as the value a path-relative-scheme-less-URL string, optionally followed by U+0023 (#) and a URL-fragment string that references the resource or element they are describing.

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

## Expected result

Invalid. The file exists, so the container rule is met. The MUST for `refines` asks for more: a fragment "that references the resource or element they are describing". `#nope` references nothing, as in `refines-target-missing` (invalid), where the element is missing from the package document.

Read literally, the container sentence of EPUB 3.3 would fail every relative URL that has a fragment. This library compares the URLs without the fragment, as EPUB 3.4 words it ("with exclude fragments set to true"; Candidate Recommendation Draft, 18 December 2026).

This does not contradict `link-fragment-missing` and `text-src-fragment-missing`, which are valid. The rules for a link in a content document and for a media overlay `text` say nothing binding about what the fragment names ([w3c/epub-specs#3145](https://github.com/w3c/epub-specs/discussions/3145)). The rule for `refines` does. That discussion did not cover `refines`; this is the library's reading of the clause.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i refines-document-fragment-missing.epub -u --advisory` | ERROR RSC-005; INVALID | `refines-document-fragment-missing.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck refines-document-fragment-missing.epub -u` | no findings; VALID | `refines-document-fragment-missing.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-005 is a fragment that no element of the document has. epubcheck does not: it reports nothing. It checks a `refines` that is only a fragment (`refines-target-missing`), but not this value.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.61.0 gave no finding here and called this book VALID ([veripublica/epubveri#157](https://github.com/veripublica/epubveri/issues/157)). 0.62.0 is the first release with the fix.

## Build

In `OEBPS/package.opf`, `<meta refines="content.xhtml#nope" property="schema:alternateName">Test content</meta>` is added to the metadata (`refines_value()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-24: First version.
