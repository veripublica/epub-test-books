# A required `select` with `size="2"` and no placeholder (valid)

- Book: `select-required-size-2.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/select-required-size-2/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#799](https://github.com/veripublica/epub-test-books/issues/799)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a select has required and size="2", and its first option has the value red. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The rule is for a display size of 1, and the display size is 2. This is a valid neighbor of select-required-no-placeholder.

## Question

In `content.xhtml`, a `select` has `required` and `size="2"`, and its first `option` has the value `red`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-select-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-select-element) (4.10.7 The select element; checked 2026-12-03):

> If a select element has a required attribute specified, does not have a multiple attribute specified, and has a display size of 1, then the select element must have a placeholder label option.

> If a select element has a required attribute specified, and has a display size of 1; and if the value of the first option element in the select element's list of options (if any) is the empty string, and that option element does not have an ancestor optgroup in between itself and the select element, then that option is the select element's placeholder label option.

## Expected result

Valid. The rule is for a display size of 1, and the display size is 2. This is a valid neighbor of `select-required-no-placeholder`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i select-required-size-2.epub -u --advisory` | no findings; VALID | `select-required-size-2.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck select-required-size-2.epub -u` | no findings; VALID | `select-required-size-2.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><select required="" size="2" aria-label="Color"><option value="red">Red</option><option value="blue">Blue</option></select></p>`.

## History

- 2026-12-03: First version.
