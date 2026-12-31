# A content document that does not state its language

- Book: `language-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/language-missing/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-103
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1153](https://github.com/veripublica/epub-test-books/issues/1153)
- Other clauses: WCAG 2.1 `language-of-page`, EPUB 3.3 `sec-epub-conf`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

`content.xhtml` has text and no `lang` or `xml:lang` on any element. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, A11Y-103 expected. Nothing in the document states its language, so a program cannot determine it, and an accessibility check reports the document. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

`content.xhtml` has text and no `lang` or `xml:lang` on any element. Does an accessibility check report it?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`language-of-page`](https://www.w3.org/TR/WCAG21/#language-of-page):

> The default human language of each web page can be programmatically determined.

EPUB 3.3, [`sec-epub-conf`](https://www.w3.org/TR/epub-33/#sec-epub-conf):

> SHOULD conform to the accessibility requirements defined in [epub-a11y-11].

## Expected result

**EPUB: valid. Accessibility: A11Y-103 expected.** Nothing in the document states its language, so a program cannot determine it, and an accessibility check reports the document. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

The `dc:language` of the package document does not help. It states the language of the publication and has no effect on its content documents.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i language-missing.epub -u --advisory` | no findings; VALID | `language-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck language-missing.epub -u` | no findings; VALID | `language-missing.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i language-missing.epub -u --advisory --accessibility` | A11Y-103 | `language-missing.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `content.xhtml`, `xml:lang="en" lang="en"` is taken off the `html` element.

## History

- 2026-12-31: First version.
