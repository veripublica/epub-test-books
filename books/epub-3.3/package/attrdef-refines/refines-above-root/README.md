# A `refines` path that climbs above the container root, `../../OEBPS/package.opf`

- Book: `refines-above-root.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/attrdef-refines/refines-above-root/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: the maintainer, beside the sets epubveri asked for after [veripublica/epubveri#157](https://github.com/veripublica/epubveri/issues/157)
- Issue: [#1087](https://github.com/veripublica/epub-test-books/issues/1087)
- Other clauses: EPUB 3.3 `attrdef-refines`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, a meta element has refines="../../OEBPS/package.opf". The first .. reaches the root directory and the second one climbs above it. Parsed against the content URL of the package document, the value still gives the content URL of the package document, a file in the container. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. With the test root https://a.example.org/A/, the base is https://a.example.org/A/OEBPS/package.opf and the value parses to https://a.example.org/OEBPS/package.opf. With https://b.example.org/B/ it parses to https://b.example.org/OEBPS/package.opf. Both keep their test host, so step 9 does not return true; both lose their /A/ or /B/, so step 10 does not either, and step 11 returns false. The note in the same section names the case: "relative URL strings containing more double-dot URL path segments than needed to reach the target file (for example, EPUB/../../../../config.xml) are disallowed".

## Question

In `package.opf`, a `meta` element has `refines="../../OEBPS/package.opf"`. The first `..` reaches the root directory and the second one climbs above it. Parsed against the content URL of the package document, the value still gives the content URL of the package document, a file in the container. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In the OCF abstract container, any URL string MUST be an absolute-url-with-fragment string or a valid-relative-ocf-URL-with-fragment string.

From the algorithm that defines a valid-relative-ocf-URL-with-fragment string, in the same section:

> 9. If testURLStringA does not start with https://a.example.org/ or testURLStringB does not start with https://b.example.org/, return true.

> 10. If testURLStringA starts with https://a.example.org/A/ and testURLStringB starts with https://b.example.org/B/, return true.

> 11. Return false.

EPUB 3.3, [`attrdef-refines`](https://www.w3.org/TR/epub-33/#attrdef-refines):

> EPUB creators MUST use as the value a path-relative-scheme-less-URL string, optionally followed by U+0023 (#) and a URL-fragment string that references the resource or element they are describing.

## Expected result

Invalid. With the test root `https://a.example.org/A/`, the base is `https://a.example.org/A/OEBPS/package.opf` and the value parses to `https://a.example.org/OEBPS/package.opf`. With `https://b.example.org/B/` it parses to `https://b.example.org/OEBPS/package.opf`. Both keep their test host, so step 9 does not return true; both lose their `/A/` or `/B/`, so step 10 does not either, and step 11 returns false. The note in the same section names the case: "relative URL strings containing more double-dot URL path segments than needed to reach the target file (for example, EPUB/../../../../config.xml) are disallowed".

The file exists, so only the depth check catches it. `sec-container-iri/href-above-root` (invalid) is the same path shape in a link.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i refines-above-root.epub -u --advisory` | ERROR RSC-026; INVALID | `refines-above-root.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck refines-above-root.epub -u` | no findings; VALID | `refines-above-root.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-026 is a path that leaves the container. epubcheck does not: it reports nothing. It checks a `refines` that is only a fragment (`refines-target-missing`), but not this value.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.61.0 gave no finding here and called this book VALID ([veripublica/epubveri#157](https://github.com/veripublica/epubveri/issues/157)). 0.62.0 is the first release with the fix.

## Build

In `OEBPS/package.opf`, `<meta refines="../../OEBPS/package.opf" property="schema:alternateName">A test book</meta>` is added to the metadata (`refines_value()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-24: First version.
