# An `img` with no `alt` in a `figure` with a caption

- Book: `img-figcaption-only.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/img-figcaption-only/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1151](https://github.com/veripublica/epub-test-books/issues/1151)
- Other clauses: WCAG 2.1 `non-text-content`, HTML-AAM 1.0 `img-element-accessible-name-computation`, HTML Living Standard `unknown-images`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An `img` with no `alt` is the only content of a `figure`, beside a `figcaption` with text. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports no certain fault. HTML-AAM takes the caption as the accessible name of the image. HTML allows the `alt` to be left out in such a `figure`, so the book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An `img` with no `alt` is the only content of a `figure`, beside a `figcaption` with text. Does an accessibility check report it as a certain fault?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`non-text-content`](https://www.w3.org/TR/WCAG21/#non-text-content):

> All non-text content that is presented to the user has a text alternative that serves the equivalent purpose, except for the situations listed below.

HTML-AAM 1.0, [`img-element-accessible-name-computation`](https://www.w3.org/TR/html-aam-1.0/#img-element-accessible-name-computation):

> If the accessible name is still empty and there are no alt or title attributes, and the img is a descendant of a figure element with a child figcaption but no other non-whitespace flow content descendants, then use the text equivalent computation of the figcaption element's subtree.

HTML Living Standard, [`unknown-images`](https://html.spec.whatwg.org/multipage/images.html#unknown-images) (checked 2026-12-31):

> In such cases, the alt attribute may be omitted, but one of the following conditions must be met as well:

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports no certain fault. HTML-AAM takes the caption as the accessible name of the image. HTML allows the `alt` to be left out in such a `figure`, so the book is a valid EPUB.

The texts pull apart: F65 looks only at four attributes and would call this a failure. A check can put it to a person as a question, which is not a finding. HTML allows it only where the author cannot describe the image, and a program cannot know that.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i img-figcaption-only.epub -u --advisory` | no findings; VALID | `img-figcaption-only.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck img-figcaption-only.epub -u` | no findings; VALID | `img-figcaption-only.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i img-figcaption-only.epub -u --advisory --accessibility` | no finding | `img-figcaption-only.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark. epubveri lists the image among the points for a person to check.

epubcheck has no accessibility report.

## Build

A generated JPEG is added to the manifest, and `content.xhtml` holds `<figure><img src="image.jpg"/><figcaption>A small gray square.</figcaption></figure>`. The accessibility metadata names the image.

## History

- 2026-12-31: First version.
