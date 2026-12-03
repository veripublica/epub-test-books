# A required `select` whose empty option is in an `optgroup`

- Book: `select-required-placeholder-in-optgroup.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/select-required-placeholder-in-optgroup/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#794](https://github.com/veripublica/epub-test-books/issues/794)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a select has required, and its first option has an empty value but is inside an optgroup. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. An option inside an optgroup is not a placeholder label option.

## Question

In `content.xhtml`, a `select` has `required`, and its first `option` has an empty value but is inside an `optgroup`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-select-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-select-element) (4.10.7 The select element; checked 2026-12-03):

> If a select element has a required attribute specified, does not have a multiple attribute specified, and has a display size of 1, then the select element must have a placeholder label option.

> If a select element has a required attribute specified, and has a display size of 1; and if the value of the first option element in the select element's list of options (if any) is the empty string, and that option element does not have an ancestor optgroup in between itself and the select element, then that option is the select element's placeholder label option.

## Expected result

Invalid. An option inside an `optgroup` is not a placeholder label option.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i select-required-placeholder-in-optgroup.epub -u --advisory` | ERROR RSC-005; INVALID | `select-required-placeholder-in-optgroup.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck select-required-placeholder-in-optgroup.epub -u` | no findings; VALID | `select-required-placeholder-in-optgroup.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><select required="" aria-label="Color"><optgroup label="Colors"><option value="">Choose</option><option value="red">Red</option></optgroup></select></p>`.

## History

- 2026-12-03: First version.
