# An empty `lang` in a content document

- Book: `language-empty.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/language-empty/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-103
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1191](https://github.com/veripublica/epub-test-books/issues/1191)
- Other clauses: WCAG 2.1 `language-of-page`, HTML Living Standard `attr-lang`, EPUB 3.3 `sec-epub-conf`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

`content.xhtml` has text, and its `html` element has `xml:lang="" lang=""`. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, A11Y-103 expected. HTML says that the empty value means an unknown language, so a program cannot determine it and an accessibility check reports the document. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

`content.xhtml` has text, and its `html` element has `xml:lang="" lang=""`. Does an accessibility check report that the document does not state its language?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`language-of-page`](https://www.w3.org/TR/WCAG21/#language-of-page):

> The default human language of each web page can be programmatically determined.

HTML Living Standard, [`attr-lang`](https://html.spec.whatwg.org/multipage/dom.html#attr-lang) (checked 2026-12-31):

> Setting the attribute to the empty string indicates that the primary language is unknown.

EPUB 3.3, [`sec-epub-conf`](https://www.w3.org/TR/epub-33/#sec-epub-conf):

> SHOULD conform to the accessibility requirements defined in [epub-a11y-11].

## Expected result

**EPUB: valid. Accessibility: A11Y-103 expected.** HTML says that the empty value means an unknown language, so a program cannot determine it and an accessibility check reports the document. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

HTML allows the empty value. A check that looks only for the attribute would miss this one.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i language-empty.epub -u --advisory` | no findings; VALID | `language-empty.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck language-empty.epub -u` | no findings; VALID | `language-empty.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i language-empty.epub -u --advisory --accessibility` | A11Y-103 | `language-empty.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `content.xhtml`, `xml:lang="en" lang="en"` on the `html` element becomes `xml:lang="" lang=""`.

## History

- 2026-12-31: First version.
