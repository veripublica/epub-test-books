# A `label` that names one input and holds another

- Book: `label-for-other-input.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/label-for-other-input/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1246](https://github.com/veripublica/epub-test-books/issues/1246)
- Other clauses: HTML Living Standard `the-label-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a label has the id of one input in for and holds another input. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. for makes the first input the one that the label names, so the label may not hold the other. label-for-own-input is the near miss.

## Question

In `content.xhtml`, a `label` has the `id` of one input in `for` and holds another input. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-label-element`](https://html.spec.whatwg.org/multipage/forms.html#the-label-element) (checked 2027-01-01):

> Phrasing content, but with no descendant labelable elements unless it is the element's labeled control, and no descendant label elements.

## Expected result

Invalid. `for` makes the first input the one that the label names, so the label may not hold the other. `label-for-own-input` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i label-for-other-input.epub -u --advisory` | no findings; VALID | `label-for-other-input.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck label-for-other-input.epub -u` | no findings; VALID | `label-for-other-input.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p><input type="text" id="q"/> <label for="q">Name <input type="text" id="z"/></label></p>`.

## History

- 2027-01-01: First version.
