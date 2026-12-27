# A `container.xml` `link` whose `href` starts with `/`

- Book: `container-link-href-absolute.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container.xml-link-elem/container-link-href-absolute/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1070
- Issue: [#1070](https://github.com/veripublica/epub-test-books/issues/1070)
- Other clauses: URL Living Standard `path-relative-scheme-less-url-string`, `path-relative-url-string`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with \<links>\<link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/>\</links> after rootfiles in META-INF/container.xml (the valid set container-links), with one change: the link href is /OEBPS/package.opf. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. /OEBPS/package.opf starts with U+002F (/), so it is not a path-relative-URL string. It is the link counterpart of rootfile-full-path-absolute.

## Question

The book is the EPUB 3 template with `<links><link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/></links>` after `rootfiles` in `META-INF/container.xml` (the valid set `container-links`), with one change: the `link` `href` is `/OEBPS/package.opf`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container.xml-link-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-link-elem):

> The value of the link element href attribute MUST be a path-relative-scheme-less-URL string [url]. The path is relative to the root directory.

URL Standard, [`path-relative-scheme-less-url-string`](https://url.spec.whatwg.org/#path-relative-scheme-less-url-string):

> A path-relative-scheme-less-URL string must be a path-relative-URL string that does not start with: a URL-scheme string, followed by U+003A (:).

URL Standard, [`path-relative-url-string`](https://url.spec.whatwg.org/#path-relative-url-string):

> A path-relative-URL string must be zero or more URL-path-segment strings, separated from each other by U+002F (/), and not start with U+002F (/).

## Expected result

Invalid. `/OEBPS/package.opf` starts with U+002F (/), so it is not a path-relative-URL string. It is the `link` counterpart of `rootfile-full-path-absolute`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i container-link-href-absolute.epub -u --advisory` | ERROR RSC-005; INVALID | `container-link-href-absolute.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck container-link-href-absolute.epub -u` | no findings; VALID | `container-link-href-absolute.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-005 is a `link` `href` that starts with `/`. epubcheck does not: it reports nothing. It does not check the form of a `link` `href` in `container.xml`, though it rejects the same value in a `rootfile` (`rootfile-full-path-absolute`).

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.59.0 gave no finding here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

`container-links` with the `link` `href` changed to `/OEBPS/package.opf` (`container_links()` in `scripts/lib/ocfvariants.py`).

## History

- 2026-12-20: First version.
