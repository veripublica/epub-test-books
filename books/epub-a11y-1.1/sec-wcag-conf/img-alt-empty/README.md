# An `img` with `alt=""`

- Book: `img-alt-empty.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/img-alt-empty/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1148](https://github.com/veripublica/epub-test-books/issues/1148)
- Other clauses: WCAG 2.1 `non-text-content`, WCAG 2.1 Techniques `H67`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An `img` has `alt=""`, which marks it as decoration. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. An empty `alt` is how HTML says that assistive technology can ignore the image. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An `img` has `alt=""`, which marks it as decoration. Does an accessibility check leave it alone?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`non-text-content`](https://www.w3.org/TR/WCAG21/#non-text-content):

> All non-text content that is presented to the user has a text alternative that serves the equivalent purpose, except for the situations listed below.

WCAG 2.1 Techniques, [H67](https://www.w3.org/WAI/WCAG21/Techniques/html/H67):

> If no title attribute is used, and the alt text is set to null (i.e., alt="") it indicates to assistive technology that the image can be safely ignored.

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. An empty `alt` is how HTML says that assistive technology can ignore the image. The book is a valid EPUB.

Whether an image really is decoration is a question for a person. This is the near miss of `img-no-text-alternative`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i img-alt-empty.epub -u --advisory` | no findings; VALID | `img-alt-empty.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck img-alt-empty.epub -u` | no findings; VALID | `img-alt-empty.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i img-alt-empty.epub -u --advisory --accessibility` | no finding | `img-alt-empty.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

A generated JPEG is added to the manifest, and `content.xhtml` holds `<p><img src="image.jpg" alt=""/> A paragraph with a decorative image.</p>`. The accessibility metadata names the image.

## History

- 2026-12-31: First version.
