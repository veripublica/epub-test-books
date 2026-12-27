# A metadata `link` with `rel="alternate record"`

- Book: `link-alternate-paired.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-alternate/link-alternate-paired/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1049
- Issue: [#1049](https://github.com/veripublica/epub-test-books/issues/1049)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The template gets the remote record link that link-hreflang-malformed uses, without its hreflang, and with rel="alternate record": \<link rel="alternate record" href="https://example.org/epub-test-books/record.xml" media-type="application/xml"/>. The remote resource is the package metadata in XML: a metadata record, and also an alternate representation of the package document. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. alternate is paired with record. record is chosen as the second keyword because the resource is a metadata record and the link already has the media-type it needs; voicing would need a refines, which alternate forbids. No book in the library uses alternate. A twin with rel="alternate" alone is valid.

## Question

The template gets the remote record link that `link-hreflang-malformed` uses, without its `hreflang`, and with `rel="alternate record"`: `<link rel="alternate record" href="https://example.org/epub-test-books/record.xml" media-type="application/xml"/>`. The remote resource is the package metadata in XML: a metadata record, and also an alternate representation of the package document. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-alternate`](https://www.w3.org/TR/epub-33/#sec-alternate):

> The alternate keyword is a subset of the HTML alternate keyword for links. It differs as follows:

> It MUST NOT be paired with other keywords.

## Expected result

Invalid. `alternate` is paired with `record`. `record` is chosen as the second keyword because the resource is a metadata record and the link already has the `media-type` it needs; `voicing` would need a `refines`, which `alternate` forbids. No book in the library uses `alternate`. A twin with `rel="alternate"` alone is valid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i link-alternate-paired.epub -u --advisory` | ERROR OPF-089; INVALID | `link-alternate-paired.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-alternate-paired.epub -u` | ERROR OPF-089; INVALID | `link-alternate-paired.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The metadata has `<link rel="alternate record" href="https://example.org/epub-test-books/record.xml" media-type="application/xml"/>` (`link_alternate_paired()` in `scripts/lib/packagevariants.py`). The record is not in the container.

## History

- 2026-12-20: First version.
