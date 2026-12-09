# A manifest `href` with a `#` that belongs to the file name

- Book: `item-href-number-sign.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-item-elem/item-href-number-sign/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#737](https://github.com/veripublica/epub-test-books/issues/737)
- Other clauses: EPUB 3.3 `sec-container-iri`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The container holds OEBPS/extra#1.xhtml, and its manifest item has href="extra#1.xhtml". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. In a URL, # starts the fragment, so this href names the file extra with the fragment 1.xhtml. A manifest href may not have a fragment, and there is no file extra.

## Question

The container holds `OEBPS/extra#1.xhtml`, and its manifest item has `href="extra#1.xhtml"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-item-elem`](https://www.w3.org/TR/epub-33/#sec-item-elem):

> Each item element identifies a publication resource by the URL [url] in its href attribute. The value MUST be an absolute- or path-relative-scheme-less-URL string [url].

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

## Expected result

Invalid. In a URL, `#` starts the fragment, so this `href` names the file `extra` with the fragment `1.xhtml`. A manifest `href` may not have a fragment, and there is no file `extra`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i item-href-number-sign.epub -u --advisory` | ERROR OPF-091, ERROR RSC-001, USAGE OPF-003; INVALID | `item-href-number-sign.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck item-href-number-sign.epub -u` | ERROR OPF-091, ERROR RSC-001, USAGE OPF-003; INVALID | `item-href-number-sign.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

USAGE OPF-003 says the container holds a file that the manifest does not list. That is the same defect seen from the container, not a second one.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

`OEBPS/extra#1.xhtml` is added to the container, to the manifest as `href="extra#1.xhtml"`, and to the spine.

## History

- 2026-12-03: First version.
