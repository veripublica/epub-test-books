# A `record` link with `refines`

- Book: `link-record-refines.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-record/link-record-refines/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1048
- Issue: [#1048](https://github.com/veripublica/epub-test-books/issues/1048)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The template gets the remote record link that link-hreflang-malformed uses, without its hreflang, plus refines="#content", pointing at the content document's manifest item, as in layout-with-refines: \<link rel="record" refines="#content" href="https://example.org/epub-test-books/record.xml" media-type="application/xml"/>. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The refines resolves, so the keyword's own rule is the only defect. record and alternate are the two link relationships that forbid refines; link-alternate-refines shows the other. The library has sets for package rendering properties used with refines (layout-with-refines, orientation-with-refines, spread-with-refines, flow-with-refines), but no other book has a link with refines. Without refines the book is valid.

## Question

The template gets the remote record link that `link-hreflang-malformed` uses, without its `hreflang`, plus `refines="#content"`, pointing at the content document's manifest item, as in `layout-with-refines`: `<link rel="record" refines="#content" href="https://example.org/epub-test-books/record.xml" media-type="application/xml"/>`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-record`](https://www.w3.org/TR/epub-33/#sec-record):

> Extends: Only applies to the EPUB publication or collection. MUST NOT be used when the refines attribute is present.

## Expected result

Invalid. The `refines` resolves, so the keyword's own rule is the only defect. `record` and `alternate` are the two link relationships that forbid `refines`; `link-alternate-refines` shows the other. The library has sets for package rendering properties used with `refines` (`layout-with-refines`, `orientation-with-refines`, `spread-with-refines`, `flow-with-refines`), but no other book has a `link` with `refines`. Without `refines` the book is valid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i link-record-refines.epub -u --advisory` | ERROR RSC-005; INVALID | `link-record-refines.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-record-refines.epub -u` | ERROR RSC-005; INVALID | `link-record-refines.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The metadata has `<link rel="record" refines="#content" href="https://example.org/epub-test-books/record.xml" media-type="application/xml"/>`; `#content` is the content document's manifest item (`link_record_refines()` in `scripts/lib/packagevariants.py`). The record is not in the container.

## History

- 2026-12-20: First version.
