# An HTML `b` in an `mi` (valid)

- Book: `mathml-mi-b.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-mathml/mathml-mi-b/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1217](https://github.com/veripublica/epub-test-books/issues/1217)
- Other clauses: EPUB 3.3 `sec-xhtml-req`, MathML 3.0 `presm.tokenchars`; MathML 3.0 `presm.html.insertion`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an mi in a math element holds an HTML b. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. A b is phrasing content, and an mi in an HTML document may hold it. MathML 3 leaves this to the document type that it is part of, and recommends it for mtext and for other leaf elements where it fits; HTML allows it for the five token elements.

## Question

In `content.xhtml`, an `mi` in a `math` element holds an HTML `b`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`mathml`](https://html.spec.whatwg.org/multipage/embedded-content-other.html#mathml) (checked 2027-01-01):

> When the MathML token elements (mi, mo, mn, ms, and mtext) are descendants of HTML elements, they may contain phrasing content elements from the HTML namespace.

EPUB 3.3, [`sec-xhtml-mathml`](https://www.w3.org/TR/epub-33/#sec-xhtml-mathml):

> Occurrences of MathML markup MUST conform to the constraints expressed in the MathML specification [mathml3], with the following additional restrictions:

MathML 3.0, [`presm.tokenchars`](https://www.w3.org/TR/MathML3/chapter3.html#presm.tokenchars):

> With the exception of the empty mspace element, token elements can contain any sequence of zero or more Unicode characters, or mglyph or malignmark elements.

MathML 3.0, [`presm.html.insertion`](https://www.w3.org/TR/MathML3/chapter3.html#presm.html.insertion):

> The recommendation is to embed other formats in MathML by extending the MathML schema to allow additional elements to be children of the mtext element or other leaf elements as appropriate to the role they serve in the expression

## Expected result

Valid. A `b` is phrasing content, and an `mi` in an HTML document may hold it. MathML 3 leaves this to the document type that it is part of, and recommends it for `mtext` and for other leaf elements where it fits; HTML allows it for the five token elements.

On its own, the sentence on what token elements can contain leaves no room for a `b`. It describes MathML by itself. For MathML combined with another format, the same chapter recommends adding elements to the leaf elements, and HTML is the format that does so here.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i mathml-mi-b.epub -u --advisory` | ERROR RSC-005; INVALID | `mathml-mi-b.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck mathml-mi-b.epub -u` | ERROR RSC-005; INVALID | `mathml-mi-b.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, a `math` element that holds `<mi><b xmlns="http://www.w3.org/1999/xhtml">x</b></mi>` is added, and the manifest item gets the `mathml` property.

## History

- 2027-01-01: First version.
