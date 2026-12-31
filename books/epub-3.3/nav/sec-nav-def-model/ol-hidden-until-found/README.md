# A navigation list with `hidden="until-found"` (valid)

- Book: `ol-hidden-until-found.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/nav/sec-nav-def-model/ol-hidden-until-found/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1210](https://github.com/veripublica/epub-test-books/issues/1210)
- Other clauses: HTML Living Standard `the-hidden-attribute`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

A nested ol in the toc nav has hidden="until-found". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. until-found is one of the two keywords of hidden in HTML, and the navigation document sets no limit on attributes.

## Question

A nested `ol` in the `toc` nav has `hidden="until-found"`. Does a validator accept the value?

## Clause

EPUB 3.3, [`sec-nav-def-model`](https://www.w3.org/TR/epub-33/#sec-nav-def-model):

> Note that there are no restrictions on the attributes allowed on these elements.

HTML Living Standard, [`the-hidden-attribute`](https://html.spec.whatwg.org/multipage/interaction.html#the-hidden-attribute) (checked 2027-01-01):

> The hidden attribute is an enumerated attribute with the following keywords and states:

> When an element has the hidden attribute in the Hidden Until Found state, it indicates that the element is hidden like the Hidden state but the content inside the element will be accessible to find-in-page and fragment navigation.

## Expected result

Valid. `until-found` is one of the two keywords of `hidden` in HTML, and the navigation document sets no limit on attributes.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i ol-hidden-until-found.epub -u --advisory` | ERROR RSC-005; INVALID | `ol-hidden-until-found.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck ol-hidden-until-found.epub -u` | no findings; VALID | `ol-hidden-until-found.epubcheck-5.4.0.txt` |

epubcheck agrees with the expected result. epubveri does not: it reports ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `OEBPS/nav.xhtml`, the content document's item gets a nested `<ol hidden="until-found">` with one link.

## History

- 2027-01-01: First version.
