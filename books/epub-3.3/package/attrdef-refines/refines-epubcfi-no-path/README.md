# A `refines` with an EPUB CFI and no path, `#epubcfi(/6/4!/4/2)` (valid)

- Book: `refines-epubcfi-no-path.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/attrdef-refines/refines-epubcfi-no-path/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: the maintainer, beside the sets epubveri asked for after [veripublica/epubveri#157](https://github.com/veripublica/epubveri/issues/157)
- Issue: [#1091](https://github.com/veripublica/epub-test-books/issues/1091)
- Other clauses: EPUB 3.3 `app-media-type-app-oebps-package`; EPUB 3.3 `sec-container-iri`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, a meta element has refines="#epubcfi(/6/4!/4/2)". With no path, the reference is to the package document itself. The EPUB CFI names the section element of content.xhtml: /6/4 is the second itemref of the spine, ! goes to its document, and /4/2 is the first element in its body. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The clause asks for a URL-fragment string that references the element described, not for an ID. A value that is only a fragment refers to the document it stands in, as #creator02 does in the clause's own example. EPUB CFI is a fragment identifier scheme registered for that document's media type, and this one references an element that exists.

## Question

In `package.opf`, a `meta` element has `refines="#epubcfi(/6/4!/4/2)"`. With no path, the reference is to the package document itself. The EPUB CFI names the `section` element of `content.xhtml`: `/6/4` is the second `itemref` of the spine, `!` goes to its document, and `/4/2` is the first element in its `body`. Does a validator accept it?

## Clause

EPUB 3.3, [`attrdef-refines`](https://www.w3.org/TR/epub-33/#attrdef-refines):

> EPUB creators MUST use as the value a path-relative-scheme-less-URL string, optionally followed by U+0023 (#) and a URL-fragment string that references the resource or element they are describing.

EPUB 3.3, [`app-media-type-app-oebps-package`](https://www.w3.org/TR/epub-33/#app-media-type-app-oebps-package):

> EPUB Canonical Fragment Identifiers are custom fragment identifiers defined for EPUB Publications. They may be used to refer to an arbitrary content within any publication resource defined for the publication.

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

## Expected result

Valid. The clause asks for a URL-fragment string that references the element described, not for an ID. A value that is only a fragment refers to the document it stands in, as `#creator02` does in the clause's own example. EPUB CFI is a fragment identifier scheme registered for that document's media type, and this one references an element that exists.

`refines-epubcfi` (valid) has the same reference with the path written out, `package.opf#epubcfi(/6/4!/4/2)`, the form the [EPUB CFI specification](https://idpf.org/epub/linking/cfi/) gives. The two parse to the same URL.

Read literally, the container sentence of EPUB 3.3 would fail every relative URL that has a fragment. This library compares the URLs without the fragment, as EPUB 3.4 words it ("with exclude fragments set to true"; Candidate Recommendation Draft, 18 December 2026).

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i refines-epubcfi-no-path.epub -u --advisory` | no findings; VALID | `refines-epubcfi-no-path.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck refines-epubcfi-no-path.epub -u` | ERROR RSC-005; INVALID | `refines-epubcfi-no-path.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: it reports nothing. epubcheck does not: it looks for an element whose ID is `epubcfi(/6/4!/4/2)` and reports that it is missing (RSC-005). It does not report the same reference with its path written out (`refines-epubcfi`).

- **epubcheck: wrong error.** The fragment is a CFI, not an ID. No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.61.0 reported RSC-005 here and called this book INVALID. 0.62.0 is the first release with the fix.

## Build

In `OEBPS/package.opf`, `<meta refines="#epubcfi(/6/4!/4/2)" property="schema:alternateName">Test content</meta>` is added to the metadata (`refines_value()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-24: First version.
