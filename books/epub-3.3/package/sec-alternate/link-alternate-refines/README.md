# An `alternate` link with `refines`

- Book: `link-alternate-refines.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-alternate/link-alternate-refines/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1048
- Issue: [#1048](https://github.com/veripublica/epub-test-books/issues/1048)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The template gets a remote link like the record link of link-hreflang-malformed, with rel="alternate" and refines="#content", pointing at the content document's manifest item, as in layout-with-refines: \<link rel="alternate" refines="#content" href="https://example.org/epub-test-books/package-alternate.xml" media-type="application/xml"/>. The remote resource is an alternate representation of the package document in XML. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The refines resolves, so the keyword's own rule is the only defect. record and alternate are the two link relationships that forbid refines; link-record-refines shows the other. No other book has a link with refines, and none uses alternate with it. Without refines the book is valid.

## Question

The template gets a remote link like the record link of `link-hreflang-malformed`, with `rel="alternate"` and `refines="#content"`, pointing at the content document's manifest item, as in `layout-with-refines`: `<link rel="alternate" refines="#content" href="https://example.org/epub-test-books/package-alternate.xml" media-type="application/xml"/>`. The remote resource is an alternate representation of the package document in XML. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-alternate`](https://www.w3.org/TR/epub-33/#sec-alternate):

> Extends: Only applies to the EPUB publication or collection. MUST NOT be used when the refines attribute is present.

> If an alternate link is included in the package document metadata, it identifies an alternate representation of the package document in the format specified in the media-type attribute.

## Expected result

Invalid. The `refines` resolves, so the keyword's own rule is the only defect. `record` and `alternate` are the two link relationships that forbid `refines`; `link-record-refines` shows the other. No other book has a `link` with `refines`, and none uses `alternate` with it. Without `refines` the book is valid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i link-alternate-refines.epub -u --advisory` | ERROR RSC-005; INVALID | `link-alternate-refines.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-alternate-refines.epub -u` | no findings; VALID | `link-alternate-refines.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-005 is `refines` on an `alternate` link. epubcheck does not: it reports nothing. It rejects `refines` on a `record` link (`link-record-refines`), but not on an `alternate` link.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.59.0 gave no finding here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

The metadata has `<link rel="alternate" refines="#content" href="https://example.org/epub-test-books/package-alternate.xml" media-type="application/xml"/>`; `#content` is the content document's manifest item (`link_alternate_refines()` in `scripts/lib/packagevariants.py`). The resource is not in the container.

## History

- 2026-12-20: First version.
