# `rel="icon"` on an `a` element (valid)

- Book: `rel-icon-on-a.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-rdfa/rel-icon-on-a/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, after the answers in w3c/epub-specs Discussion #3152
- Issue: [#1295](https://github.com/veripublica/epub-test-books/issues/1295)
- Other clauses: HTML+RDFa 1.1 `extensions-to-the-html5-syntax`, HTML Living Standard `rel-icon`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an a element that links to about.xhtml has rel="icon". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. HTML has the keyword icon for link elements only, but RDFa allows rel on every element, and icon is a well-formed RDFa term. EPUB 3.3 makes the RDFa content model valid.

## Question

In `content.xhtml`, an `a` element that links to `about.xhtml` has `rel="icon"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-rdfa`](https://www.w3.org/TR/epub-33/#sec-xhtml-rdfa):

> The [html-rdfa] specification defines changes to the [html] content model when authors use RDFa attributes. This modified content model is valid in XHTML content documents.

HTML+RDFa 1.1, [`extensions-to-the-html5-syntax`](https://www.w3.org/TR/html-rdfa/#extensions-to-the-html5-syntax):

> If HTML+RDFa document conformance is desired, all RDFa attributes and valid values (including CURIEs), as listed in RDFa Core 1.1, Section 2.1: The RDFa Attributes, MUST be allowed and validate as conforming when used in an HTML4, HTML5 or XHTML5 document.

HTML Living Standard, [`rel-icon`](https://html.spec.whatwg.org/multipage/links.html#rel-icon) (checked 2027-01-01):

> The icon keyword may be used with link elements.

## Expected result

Valid. HTML has the keyword icon for link elements only, but RDFa allows rel on every element, and icon is a well-formed RDFa term. EPUB 3.3 makes the RDFa content model valid.

The two specifications can be read against each other here, so the question was asked in [w3c/epub-specs Discussion #3152](https://github.com/w3c/epub-specs/discussions/3152). An answer from a member of the W3C team reads `rel="icon"` as allowed. `rel-next-twice` is the set for a `rel` value that RDFa does not make valid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i rel-icon-on-a.epub -u --advisory` | no findings; VALID | `rel-icon-on-a.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck rel-icon-on-a.epub -u` | no findings; VALID | `rel-icon-on-a.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<p><a href="about.xhtml" rel="icon">About this book</a></p>`.

## History

- 2027-01-01: First version.
