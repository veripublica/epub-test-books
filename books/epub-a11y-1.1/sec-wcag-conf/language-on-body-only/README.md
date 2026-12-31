# `xml:lang` on `body` and not on `html`

- Book: `language-on-body-only.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/language-on-body-only/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1154](https://github.com/veripublica/epub-test-books/issues/1154)
- Other clauses: WCAG 2.1 `language-of-page`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

`content.xhtml` has `xml:lang` on `body` and no language on `html`. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. The language of all the text in `body` can be determined. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

`content.xhtml` has `xml:lang` on `body` and no language on `html`. Does an accessibility check accept it?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`language-of-page`](https://www.w3.org/TR/WCAG21/#language-of-page):

> The default human language of each web page can be programmatically determined.

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. The language of all the text in `body` can be determined. The book is a valid EPUB.

WCAG's technique H57 asks for the attribute on `html`, which is the better place. A technique is one way to meet a criterion, not the only one. This is the near miss of `language-missing`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i language-on-body-only.epub -u --advisory` | no findings; VALID | `language-on-body-only.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck language-on-body-only.epub -u` | no findings; VALID | `language-on-body-only.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i language-on-body-only.epub -u --advisory --accessibility` | no finding | `language-on-body-only.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `content.xhtml`, `xml:lang="en" lang="en"` is taken off the `html` element, and `body` gets `xml:lang="en"`.

## History

- 2026-12-31: First version.
