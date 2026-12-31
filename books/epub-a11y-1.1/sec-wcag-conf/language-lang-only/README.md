# `lang` with no `xml:lang`

- Book: `language-lang-only.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/language-lang-only/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1192](https://github.com/veripublica/epub-test-books/issues/1192)
- Other clauses: WCAG 2.1 `language-of-page`, HTML Living Standard `language`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The `html` element of `content.xhtml` has `lang="en"` and no `xml:lang`. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. HTML takes the language from `lang` when there is no `xml:lang`. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The `html` element of `content.xhtml` has `lang="en"` and no `xml:lang`. Does an accessibility check accept it?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`language-of-page`](https://www.w3.org/TR/WCAG21/#language-of-page):

> The default human language of each web page can be programmatically determined.

HTML Living Standard, [`language`](https://html.spec.whatwg.org/multipage/dom.html#language) (checked 2026-12-31):

> If node is an HTML element or an element in the SVG namespace, and it has a lang in no namespace attribute set

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. HTML takes the language from `lang` when there is no `xml:lang`. The book is a valid EPUB.

This is a near miss of `language-missing`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i language-lang-only.epub -u --advisory` | no findings; VALID | `language-lang-only.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck language-lang-only.epub -u` | no findings; VALID | `language-lang-only.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i language-lang-only.epub -u --advisory --accessibility` | no finding | `language-lang-only.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `content.xhtml`, `xml:lang="en"` is taken off the `html` element.

## History

- 2026-12-31: First version.
