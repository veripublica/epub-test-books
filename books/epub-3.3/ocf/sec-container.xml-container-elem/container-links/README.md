# `container.xml` with a `links` element holding one `link` (valid)

- Book: `container-links.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container.xml-container-elem/container-links/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1069
- Issue: [#1069](https://github.com/veripublica/epub-test-books/issues/1069)
- Other clauses: EPUB 3.3 `sec-container.xml-links-elem`, `sec-container.xml-link-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In META-INF/container.xml, after rootfiles, the container gains:

xml
\<links>
  \<link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/>
\</links>


The href names the package document, the file the rootfile also names. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. links is the second child of container, and its one link has a path-relative-scheme-less href, a media type and one rel token. The package document is a resource needed to process the container. The rel value need only be a space-separated list of tokens, and EPUB 3.3 gives no list of values for it, so related is as good as any. No book in the library has a links element.

## Question

In `META-INF/container.xml`, after `rootfiles`, the container gains:

```xml
<links>
  <link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/>
</links>
```

The `href` names the package document, the file the `rootfile` also names. Nothing else changes from the EPUB 3 template. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-container.xml-container-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-container-elem):

> In this order:

> rootfiles [exactly one]

> links [0 or 1]

EPUB 3.3, [`sec-container.xml-links-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-links-elem):

> The links element identifies resources necessary for the processing of the OCF ZIP container.

> link [1 or more]

EPUB 3.3, [`sec-container.xml-link-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-link-elem):

> The value of the link element href attribute MUST be a path-relative-scheme-less-URL string [url]. The path is relative to the root directory.

> The value of the attribute MUST be a media type [rfc2046].

> The value of the attribute MUST be a space-separated list of tokens.

## Expected result

Valid. `links` is the second child of `container`, and its one `link` has a path-relative-scheme-less `href`, a media type and one `rel` token. The package document is a resource needed to process the container. The `rel` value need only be a space-separated list of tokens, and EPUB 3.3 gives no list of values for it, so `related` is as good as any. No book in the library has a `links` element.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i container-links.epub -u --advisory` | no findings; VALID | `container-links.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck container-links.epub -u` | no findings; VALID | `container-links.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `META-INF/container.xml`, `<links><link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/></links>` follows `rootfiles` (`container_links()` in `scripts/lib/ocfvariants.py`).

## History

- 2026-12-20: First version.
