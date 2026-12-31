# An `input type="image"` with no name

- Book: `input-image-no-name.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/input-image-no-name/build.py`
- Origin: built here
- Expected: invalid
- Accessibility: A11Y-101
- Marks: none
- Asked for by: epubveri, after its review of the first 21 accessibility sets
- Issue: [#1169](https://github.com/veripublica/epub-test-books/issues/1169)
- Other clauses: WCAG 2.1 `non-text-content`, WCAG 2.1 Techniques `F65`, EPUB 3.3 `sec-xhtml-req`, HTML Living Standard `attr-input-alt`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An `input type="image"` has no `alt`, no other attribute that names it, and no `label`. Everything else is the EPUB 3 template, which raises no finding.

Expected result: invalid as an EPUB. For accessibility, A11Y-101 expected. The image is a button, and nothing says what the button does, so an accessibility check reports it. It is also an invalid EPUB, because HTML requires the `alt` attribute here.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An `input type="image"` has no `alt`, no other attribute that names it, and no `label`. Does an accessibility check report it?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`non-text-content`](https://www.w3.org/TR/WCAG21/#non-text-content):

> If non-text content is a control or accepts user input, then it has a name that describes its purpose. (Refer to Success Criterion 4.1.2 for additional requirements for controls and content that accepts user input.)

WCAG 2.1 Techniques, [F65](https://www.w3.org/WAI/WCAG21/Techniques/failures/F65):

> Check if the alt attribute is present.

> Check if aria-labelledby attribute is present AND references one or more id attributes in the page AND check if aria-labelledby is accessibility supported.

> Check if the aria-label attribute is present AND check if aria-label is accessibility supported.

> Check if the title attribute is present AND check if title is accessibility supported.

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`attr-input-alt`](https://html.spec.whatwg.org/multipage/input.html#attr-input-alt) (checked 2026-12-31):

> The alt attribute must be present, and must contain a non-empty string giving the label that would be appropriate for an equivalent button if the image was unavailable.

## Expected result

**EPUB: invalid. Accessibility: A11Y-101 expected.** The image is a button, and nothing says what the button does, so an accessibility check reports it. It is also an invalid EPUB, because HTML requires the `alt` attribute here.

HTML-AAM lets a browser use a default such as "Submit" for such a button. That says nothing about its purpose.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i input-image-no-name.epub -u --advisory` | ERROR RSC-005; INVALID | `input-image-no-name.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-image-no-name.epub -u` | ERROR RSC-005; INVALID | `input-image-no-name.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i input-image-no-name.epub -u --advisory --accessibility` | A11Y-101 | `input-image-no-name.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report. Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

A generated JPEG is added to the manifest, and `content.xhtml` holds `<p><input type="image" src="image.jpg"/></p>`. The accessibility metadata names the image.

## History

- 2026-12-31: First version.
