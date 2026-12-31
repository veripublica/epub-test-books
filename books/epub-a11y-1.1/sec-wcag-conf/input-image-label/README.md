# An `input type="image"` named by its `label`

- Book: `input-image-label.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-wcag-conf/input-image-label/build.py`
- Origin: built here
- Expected: invalid
- Accessibility: no finding
- Marks: none
- Asked for by: epubveri, after its review of the first 21 accessibility sets
- Issue: [#1168](https://github.com/veripublica/epub-test-books/issues/1168)
- Other clauses: WCAG 2.1 `non-text-content`, HTML-AAM 1.0 `input-type-image-element-accessible-name-computation`, EPUB 3.3 `sec-xhtml-req`, HTML Living Standard `attr-input-alt`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An `input type="image"` has no `alt`, and a `label` with text belongs to it. Everything else is the EPUB 3 template, which raises no finding.

Expected result: invalid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing: the `label` gives the button its name. The book is an invalid EPUB all the same, because HTML requires the `alt` attribute here.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An `input type="image"` has no `alt`, and a `label` with text belongs to it. Does an accessibility check accept the label as its name, although the book is an invalid EPUB?

## Clause

EPUB Accessibility 1.1, [`sec-wcag-conf`](https://www.w3.org/TR/epub-a11y-11/#sec-wcag-conf):

> MUST, for whichever version of WCAG 2 selected, meet the requirements of Level A, but it is strongly recommended that it meet the requirements of Level AA.

WCAG 2.1, [`non-text-content`](https://www.w3.org/TR/WCAG21/#non-text-content):

> If non-text content is a control or accepts user input, then it has a name that describes its purpose. (Refer to Success Criterion 4.1.2 for additional requirements for controls and content that accepts user input.)

HTML-AAM 1.0, [`input-type-image-element-accessible-name-computation`](https://www.w3.org/TR/html-aam-1.0/#input-type-image-element-accessible-name-computation):

> If the accessible name is still empty: use the text equivalent computation of the associated label element's subtree - if more than one label is associated; concatenate their subtrees by DOM order, delimited by spaces.

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`attr-input-alt`](https://html.spec.whatwg.org/multipage/input.html#attr-input-alt) (checked 2026-12-31):

> The alt attribute must be present, and must contain a non-empty string giving the label that would be appropriate for an equivalent button if the image was unavailable.

## Expected result

**EPUB: invalid. Accessibility: no finding expected.** An accessibility check reports nothing: the `label` gives the button its name. The book is an invalid EPUB all the same, because HTML requires the `alt` attribute here.

This is the near miss of `input-image-no-name`. F65 looks only at four attributes and would call this a failure; HTML-AAM counts the `label` before any of `alt` and `title`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i input-image-label.epub -u --advisory` | ERROR RSC-005; INVALID | `input-image-label.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-image-label.epub -u` | ERROR RSC-005; INVALID | `input-image-label.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i input-image-label.epub -u --advisory --accessibility` | no finding | `input-image-label.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report. Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

A generated JPEG is added to the manifest, and `content.xhtml` holds `<p><label for="go">Send</label> <input type="image" id="go" src="image.jpg"/></p>`. The accessibility metadata names the image.

## History

- 2026-12-31: First version.
