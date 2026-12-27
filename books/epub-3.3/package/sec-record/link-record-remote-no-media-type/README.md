# A `record` link outside the container with no `media-type`

- Book: `link-record-remote-no-media-type.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-record/link-record-remote-no-media-type/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1053
- Issue: [#1053](https://github.com/veripublica/epub-test-books/issues/1053)
- Other clauses: EPUB 3.3 `sec-link-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The template gets the remote record link that link-hreflang-malformed uses, without its hreflang and without its media-type: \<link rel="record" href="https://example.org/epub-test-books/record.xml"/>. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The record keyword's own sentence asks for media-type "when this keyword is specified", with no exception for a record outside the container. The link element section gives the general rule for every linked resource, and the keyword's sentence is the narrower rule, which wins for record. Read the other way, the keyword's sentence would only repeat what the link section already requires inside the container. EPUB 3.4 (Candidate Recommendation Draft, 18 December 2026) keeps both sentences unchanged.

## Question

The template gets the remote record link that `link-hreflang-malformed` uses, without its `hreflang` and without its `media-type`: `<link rel="record" href="https://example.org/epub-test-books/record.xml"/>`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-record`](https://www.w3.org/TR/epub-33/#sec-record):

> The media type of the record MUST be identified in the media-type attribute when this keyword is specified.

EPUB 3.3, [`sec-link-elem`](https://www.w3.org/TR/epub-33/#sec-link-elem):

> The media-type attribute is OPTIONAL when a linked resource is located outside the EPUB container, as more than one media type could be served from the same URL [url]. EPUB creators MUST specify the attribute for all linked resources within the EPUB container.

## Expected result

Invalid. The `record` keyword's own sentence asks for `media-type` "when this keyword is specified", with no exception for a record outside the container. The `link` element section gives the general rule for every linked resource, and the keyword's sentence is the narrower rule, which wins for `record`. Read the other way, the keyword's sentence would only repeat what the `link` section already requires inside the container. EPUB 3.4 (Candidate Recommendation Draft, 18 December 2026) keeps both sentences unchanged.

The other reading takes the `link` section's OPTIONAL as the rule for every remote link, `record` included; on it, the book is valid. `link-media-type-missing` covers a link inside the container, where both sentences agree; this book separates them. `voicing` has the same sentence for its audio file.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i link-record-remote-no-media-type.epub -u --advisory` | ERROR OPF-094; INVALID | `link-record-remote-no-media-type.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-record-remote-no-media-type.epub -u` | ERROR OPF-094; INVALID | `link-record-remote-no-media-type.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message. OPF-094 is the `record` link with no `media-type`; both apply the keyword's rule to a remote record too.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The package metadata gets `<link rel="record" href="https://example.org/epub-test-books/record.xml"/>` (`REMOTE_RECORD` in `scripts/lib/packagevariants.py`, the URL of `link-hreflang-malformed`). The link has no `media-type` and no `hreflang`.

## History

- 2026-12-20: First version.
