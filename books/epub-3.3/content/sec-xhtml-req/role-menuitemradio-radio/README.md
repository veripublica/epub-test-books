# A radio button with the role `menuitemradio` (valid)

- Book: `role-menuitemradio-radio.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-menuitemradio-radio/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1222](https://github.com/veripublica/epub-test-books/issues/1222)
- Other clauses: HTML Living Standard `wai-aria`, ARIA in HTML `el-input-radio`, WAI-ARIA 1.2 `requiredState`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type radio in a menu has role="menuitemradio" and no aria-checked. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The role needs a checked state, and the radio button gives it. The button stands in an element with the role menu, as the role requires.

## Question

In `content.xhtml`, an `input` of type `radio` in a menu has `role="menuitemradio"` and no `aria-checked`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-input-radio`](https://www.w3.org/TR/html-aria/#el-input-radio):

> The HTML checked attribute can be used instead of the aria-checked attribute for the menuitemradio role when used on type=radio.

WAI-ARIA 1.2, [`requiredState`](https://www.w3.org/TR/wai-aria-1.2/#requiredState):

> Content authors MUST provide a non-empty value for required states and properties.

> A host language attribute with the appropriate implicit WAI-ARIA semantic fulfills this requirement.

WAI-ARIA 1.2, [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio):

> In order to identify that they are related widgets, authors MUST ensure that menu item radios are owned by an element with role menu or menubar, or by a role group which itself is owned by an element with role menu or menubar.

## Expected result

Valid. The role needs a checked state, and the radio button gives it. The button stands in an element with the role `menu`, as the role requires.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-menuitemradio-radio.epub -u --advisory` | ERROR RSC-005; INVALID | `role-menuitemradio-radio.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-menuitemradio-radio.epub -u` | no findings; VALID | `role-menuitemradio-radio.epubcheck-5.4.0.txt` |

epubcheck agrees with the expected result. epubveri does not: it reports ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<div role="menu" aria-label="Text size"><input type="radio" name="size" role="menuitemradio" aria-label="Small"/></div>`.

## History

- 2027-01-01: First version.
