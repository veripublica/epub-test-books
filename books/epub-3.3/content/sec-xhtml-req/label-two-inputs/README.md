# A `label` that holds two inputs

- Book: `label-two-inputs.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/label-two-inputs/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1245](https://github.com/veripublica/epub-test-books/issues/1245)
- Other clauses: HTML Living Standard `the-label-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a label with no for holds two text inputs. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The first input is the one that the label names. The second is a labelable element too, and a label may not hold any other.

## Question

In `content.xhtml`, a `label` with no `for` holds two text inputs. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-label-element`](https://html.spec.whatwg.org/multipage/forms.html#the-label-element) (checked 2027-01-01):

> Phrasing content, but with no descendant labelable elements unless it is the element's labeled control, and no descendant label elements.

> If the for attribute is not specified, but the label element has a labelable element descendant, then the first such descendant in tree order is the label element's labeled control.

## Expected result

Invalid. The first input is the one that the label names. The second is a labelable element too, and a label may not hold any other.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i label-two-inputs.epub -u --advisory` | no findings; VALID | `label-two-inputs.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck label-two-inputs.epub -u` | no findings; VALID | `label-two-inputs.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p><label>Name <input type="text"/> <input type="text"/></label></p>`.

## History

- 2027-01-01: First version.
