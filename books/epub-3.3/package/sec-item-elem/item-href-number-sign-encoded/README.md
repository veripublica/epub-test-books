# A manifest `href` that writes the `#` of a file name as `%23` (valid)

- Book: `item-href-number-sign-encoded.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-item-elem/item-href-number-sign-encoded/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#738](https://github.com/veripublica/epub-test-books/issues/738)
- Other clauses: EPUB 3.3 `sec-container-iri`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The container holds OEBPS/extra#1.xhtml, and its manifest item has href="extra%231.xhtml". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. %23 is a # that does not start a fragment, so the href names the file. # is not among the characters a file name may not have. This is the valid twin of item-href-number-sign.

## Question

The container holds `OEBPS/extra#1.xhtml`, and its manifest item has `href="extra%231.xhtml"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-item-elem`](https://www.w3.org/TR/epub-33/#sec-item-elem):

> Each item element identifies a publication resource by the URL [url] in its href attribute. The value MUST be an absolute- or path-relative-scheme-less-URL string [url].

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

## Expected result

Valid. `%23` is a `#` that does not start a fragment, so the `href` names the file. `#` is not among the characters a file name may not have. This is the valid twin of `item-href-number-sign`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i item-href-number-sign-encoded.epub -u --advisory` | no findings; VALID | `item-href-number-sign-encoded.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck item-href-number-sign-encoded.epub -u` | no findings; VALID | `item-href-number-sign-encoded.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/extra#1.xhtml` is added to the container, to the manifest as `href="extra%231.xhtml"`, and to the spine.

## History

- 2026-12-03: First version.
