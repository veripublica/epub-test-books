# An `annotation-xml` that holds OpenMath (valid)

- Book: `mathml-annotation-openmath.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-mathml/mathml-annotation-openmath/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1218](https://github.com/veripublica/epub-test-books/issues/1218)
- Other clauses: MathML 3.0 `mixing.elements.annotation.xml`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a formula has an annotation-xml with encoding="application/openmath+xml", and it holds OpenMath. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. encoding names the data format, and the MathML specification has an example with this value. The two values that EPUB 3.3 asks for are only for Content MathML, which mathml-annotation-bad-encoding shows.

## Question

In `content.xhtml`, a formula has an `annotation-xml` with `encoding="application/openmath+xml"`, and it holds OpenMath. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-mathml`](https://www.w3.org/TR/epub-33/#sec-xhtml-mathml):

> The math element MUST contain only Presentation MathML, except within the annotation-xml element.

MathML 3.0, [`mixing.elements.annotation.xml`](https://www.w3.org/TR/MathML3/chapter5.html#mixing.elements.annotation.xml):

> The encoding attribute describes the content type of the annotation. The value of the encoding attribute may contain a media type that identifies the data format for the encoding data.

MathML 3.0, [`mixing.elements.annotation.xml`](https://www.w3.org/TR/MathML3/chapter5.html#mixing.elements.annotation.xml):

> <annotation-xml encoding="application/openmath+xml">

## Expected result

Valid. `encoding` names the data format, and the MathML specification has an example with this value. The two values that EPUB 3.3 asks for are only for Content MathML, which `mathml-annotation-bad-encoding` shows.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i mathml-annotation-openmath.epub -u --advisory` | ERROR RSC-005; INVALID | `mathml-annotation-openmath.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck mathml-annotation-openmath.epub -u` | ERROR RSC-005 (2 times); INVALID | `mathml-annotation-openmath.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, a `math` element that holds `<semantics><mi>x</mi><annotation-xml encoding="application/openmath+xml"><OMV xmlns="http://www.openmath.org/OpenMath" name="x"/></annotation-xml></semantics>` is added, and the manifest item gets the `mathml` property.

## History

- 2027-01-01: First version.
