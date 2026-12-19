# A rootfile `full-path` that starts with `/`

- Book: `rootfile-full-path-absolute.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container.xml-rootfile-elem/rootfile-full-path-absolute/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1017
- Issue: [#1017](https://github.com/veripublica/epub-test-books/issues/1017)
- Other clauses: URL Living Standard `path-relative-scheme-less-url-string`, `path-relative-url-string`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In META-INF/container.xml, the rootfile has full-path="/OEBPS/package.opf", which still resolves to the package document. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A value starting with / is a path-absolute-URL string, not a path-relative one. URLs in META-INF are parsed with the container root URL as base (§4.2.6.2), and parsing / against it gives the root (§4.2.5), so the package document is found; only the form is wrong, as in item-href-path-absolute. rootfile-absolute-path covers the same value under OCF 2.0.1, whose rule is RFC 3986 "path-rootless"; EPUB 3.3 has no rootfile set for it.

## Question

In `META-INF/container.xml`, the `rootfile` has `full-path="/OEBPS/package.opf"`, which still resolves to the package document. Does a validator reject the form of the URL?

## Clause

EPUB 3.3, [`sec-container.xml-rootfile-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-rootfile-elem):

> The value of the attribute MUST be a path-relative-scheme-less-URL string [url]. The path is relative to the root directory.

URL Living Standard, [`path-relative-scheme-less-url-string`](https://url.spec.whatwg.org/#path-relative-scheme-less-url-string):

> A path-relative-scheme-less-URL string must be a path-relative-URL string that does not start with: a URL-scheme string, followed by U+003A (:).

URL Living Standard, [`path-relative-url-string`](https://url.spec.whatwg.org/#path-relative-url-string):

> A path-relative-URL string must be zero or more URL-path-segment strings, separated from each other by U+002F (/), and not start with U+002F (/).

## Expected result

Invalid. A value starting with `/` is a path-absolute-URL string, not a path-relative one. URLs in `META-INF` are parsed with the container root URL as base ([§4.2.6.2](https://www.w3.org/TR/epub-33/#sec-parsing-urls-metainf)), and parsing `/` against it gives the root ([§4.2.5](https://www.w3.org/TR/epub-33/#sec-container-iri)), so the package document is found; only the form is wrong, as in `item-href-path-absolute`. `rootfile-absolute-path` covers the same value under OCF 2.0.1, whose rule is RFC 3986 "path-rootless"; EPUB 3.3 has no rootfile set for it.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i rootfile-full-path-absolute.epub -u --advisory` | FATAL OPF-002; INVALID | `rootfile-full-path-absolute.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck rootfile-full-path-absolute.epub -u` | ERROR RSC-026; INVALID | `rootfile-full-path-absolute.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. epubcheck reports the URL form (RSC-026). epubveri stops with FATAL OPF-002, "OPF package document not found": it does not parse the value against the container root URL, which would find the package document, but its verdict rests on the leading slash all the same.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `META-INF/container.xml`, the `rootfile` has `full-path="/OEBPS/package.opf"` (`rootfile_path_absolute()` in `scripts/lib/ocfvariants.py`).

## History

- 2026-12-19: First version.
