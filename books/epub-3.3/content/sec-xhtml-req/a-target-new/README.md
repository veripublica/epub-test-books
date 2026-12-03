# A link with `target="_new"`

- Book: `a-target-new.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/a-target-new/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#836](https://github.com/veripublica/epub-test-books/issues/836)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has target="_new". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Names that start with _ are reserved, and _new is not one of the four keywords.

## Question

In `content.xhtml`, a link has `target="_new"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`navigable-target-names`](https://html.spec.whatwg.org/multipage/document-sequences.html#navigable-target-names) (7.3.1.7 Navigable target names; checked 2026-12-03):

> A valid navigable target name is any string with at least one character that does not contain both an ASCII tab or newline and a U+003C (<), and it does not start with a U+005F (_).

> A valid navigable target name or keyword is any string that is either a valid navigable target name or that is an ASCII case-insensitive match for one of: _blank, _self, _parent, or _top.

## Expected result

Invalid. Names that start with `_` are reserved, and `_new` is not one of the four keywords.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i a-target-new.epub -u --advisory` | ERROR RSC-005; INVALID | `a-target-new.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck a-target-new.epub -u` | ERROR RSC-005; INVALID | `a-target-new.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><a href="about.xhtml" target="_new">About this book</a></p>`.

## History

- 2026-12-03: First version.
