# A Content MathML annotation with `encoding="application/mathml-content+xml"`

- Book: `mathml-annotation-content-mime.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-mathml/mathml-annotation-content-mime/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #997
- Issue: [#997](https://github.com/veripublica/epub-test-books/issues/997)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

Start from mathml-annotation-content, and change the annotation-xml encoding from MathML-Content to application/mathml-content+xml; name="contentequiv" and the manifest item's mathml property stay. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The clause names two allowed values; mathml-annotation-content uses the first, and this book uses the second. A checker that accepts only one of the two would reject it.

## Question

Start from `mathml-annotation-content`, and change the `annotation-xml` `encoding` from `MathML-Content` to `application/mathml-content+xml`; `name="contentequiv"` and the manifest item's `mathml` property stay. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-mathml`](https://www.w3.org/TR/epub-33/#sec-xhtml-mathml):

> When EPUB creators include Content MathML per the previous condition, they MUST set the given annotation-xml element's encoding attribute to either of the functionally-equivalent values MathML-Content or application/mathml-content+xml, and the name attribute to contentequiv.

## Expected result

Valid. The clause names two allowed values; `mathml-annotation-content` uses the first, and this book uses the second. A checker that accepts only one of the two would reject it.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i mathml-annotation-content-mime.epub -u --advisory` | no findings; VALID | `mathml-annotation-content-mime.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck mathml-annotation-content-mime.epub -u` | no findings; VALID | `mathml-annotation-content-mime.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`mathml-annotation-content` with the `annotation-xml` `encoding` changed from `MathML-Content` to `application/mathml-content+xml`.

## History

- 2026-12-19: First version.
