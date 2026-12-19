# A manifest `href` with a query, `extra.xhtml?x`

- Book: `item-href-query.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-item-elem/item-href-query/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1022
- Issue: [#1022](https://github.com/veripublica/epub-test-books/issues/1022)
- Other clauses: URL Living Standard `path-relative-scheme-less-url-string`, `path-relative-url-string`, `url-path-segment-string`; EPUB 3.3 `sec-container-iri`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

OEBPS/extra.xhtml is added to the container, to the manifest as href="extra.xhtml?x", and to the spine, in the way item-href-number-sign adds its file. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A path segment cannot hold ?; the URL Standard adds the query only at the level of a relative-URL string, so extra.xhtml?x is not a path-relative-scheme-less-URL string. After parsing, the URL keeps its query and is not the content URL of extra.xhtml. The EPUB 3 set item-href-query-only (href="?x") also names the package document itself, so a checker that catches the self-reference passes it without checking the query.

## Question

`OEBPS/extra.xhtml` is added to the container, to the manifest as `href="extra.xhtml?x"`, and to the spine, in the way `item-href-number-sign` adds its file. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-item-elem`](https://www.w3.org/TR/epub-33/#sec-item-elem):

> Each item element identifies a publication resource by the URL [url] in its href attribute. The value MUST be an absolute- or path-relative-scheme-less-URL string [url].

URL Living Standard, [`path-relative-scheme-less-url-string`](https://url.spec.whatwg.org/#path-relative-scheme-less-url-string):

> A path-relative-scheme-less-URL string must be a path-relative-URL string that does not start with: a URL-scheme string, followed by U+003A (:).

URL Living Standard, [`path-relative-url-string`](https://url.spec.whatwg.org/#path-relative-url-string):

> A path-relative-URL string must be zero or more URL-path-segment strings, separated from each other by U+002F (/), and not start with U+002F (/).

URL Living Standard, [`url-path-segment-string`](https://url.spec.whatwg.org/#url-path-segment-string), what a URL-path-segment string is:

> zero or more URL units excluding U+002F (/) and U+003F (?), that together are not a single-dot URL path segment or a double-dot URL path segment.

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

## Expected result

Invalid. A path segment cannot hold `?`; the URL Standard adds the query only at the level of a relative-URL string, so `extra.xhtml?x` is not a path-relative-scheme-less-URL string. After parsing, the URL keeps its query and is not the content URL of `extra.xhtml`. The EPUB 3 set `item-href-query-only` (`href="?x"`) also names the package document itself, so a checker that catches the self-reference passes it without checking the query.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i item-href-query.epub -u --advisory` | ERROR RSC-033; INVALID | `item-href-query.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck item-href-query.epub -u` | ERROR RSC-033; INVALID | `item-href-query.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/extra.xhtml` is added to the container, to the manifest as `href="extra.xhtml?x"`, and to the spine, in the way `item-href-number-sign` adds its file.

## History

- 2026-12-19: First version.
- 2026-12-20: The expected result names the EPUB 3 set `item-href-query-only`, the one it means, not the EPUB 2 set (#1022, reported by paskal).
