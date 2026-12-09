# A `form` with `name`, `target`, `autocomplete`, `novalidate` and `accept-charset` (valid)

- Book: `form-attributes.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/form-attributes/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#760](https://github.com/veripublica/epub-test-books/issues/760)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a form has the attributes name, target, autocomplete, novalidate and accept-charset. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. HTML defines all five attributes on form, and each has a value its definition allows.

## Question

In `content.xhtml`, a `form` has the attributes `name`, `target`, `autocomplete`, `novalidate` and `accept-charset`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-form-element`](https://html.spec.whatwg.org/multipage/forms.html#the-form-element) (4.10.3 The form element; checked 2026-12-03):

> The accept-charset attribute gives the character encodings that are to be used for the submission. If specified, the value must be an ASCII case-insensitive match for "UTF-8".

> The action, enctype, method, novalidate, and target attributes are attributes for form submission.

## Expected result

Valid. HTML defines all five attributes on `form`, and each has a value its definition allows.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i form-attributes.epub -u --advisory` | no findings; VALID | `form-attributes.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck form-attributes.epub -u` | no findings; VALID | `form-attributes.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<form action="about.xhtml" name="search" target="_blank" autocomplete="off" novalidate="" accept-charset="utf-8"> <p><input type="text" name="word" aria-label="Word"/></p> </form>`. The manifest item of `content.xhtml` has the `scripted` property, because the document has a `form`.

## History

- 2026-12-03: First version.
