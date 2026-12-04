# A `button` with `command` and `commandfor` (valid)

- Book: `button-command.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/button-command/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#763](https://github.com/veripublica/epub-test-books/issues/763)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a button has command="show-popover" and commandfor, which names a div with popover. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. HTML defines both attributes on button, and commandfor names an element that is there.

## Question

In `content.xhtml`, a `button` has `command="show-popover"` and `commandfor`, which names a `div` with `popover`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-button-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-button-element) (4.10.6 The button element; checked 2026-12-03):

> If specified, the commandfor attribute value must be the ID of an element in the same tree as the button with the commandfor attribute.

## Expected result

Valid. HTML defines both attributes on `button`, and `commandfor` names an element that is there.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i button-command.epub -u --advisory` | no findings; VALID | `button-command.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck button-command.epub -u` | no findings; VALID | `button-command.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><button type="button" command="show-popover" commandfor="note">Show the note</button></p> <div id="note" popover="auto">A note.</div>`.

## History

- 2026-12-03: First version.
