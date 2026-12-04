# Two `details` elements with the same `name` (valid)

- Book: `details-name.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/details-name/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#818](https://github.com/veripublica/epub-test-books/issues/818)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, two details elements have name="notes", and neither is open. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. name makes a group, and a group may have several closed members.

## Question

In `content.xhtml`, two `details` elements have `name="notes"`, and neither is open. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-details-element`](https://html.spec.whatwg.org/multipage/interactive-elements.html#the-details-element) (4.11.1 The details element; checked 2026-12-03):

> The name content attribute gives the name of the group of related details elements that the element is a member of.

> A document must not contain more than one details element in the same details name group that has the open attribute present.

## Expected result

Valid. `name` makes a group, and a group may have several closed members.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i details-name.epub -u --advisory` | no findings; VALID | `details-name.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck details-name.epub -u` | no findings; VALID | `details-name.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<details name="notes"><summary>One</summary><p>The first note.</p></details> <details name="notes"><summary>Two</summary><p>The second note.</p></details>`.

## History

- 2026-12-03: First version.
