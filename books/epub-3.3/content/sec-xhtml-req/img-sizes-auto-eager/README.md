# An `img` with `sizes="auto"` and no `loading="lazy"`

- Book: `img-sizes-auto-eager.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/img-sizes-auto-eager/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1008
- Issue: [#1008](https://github.com/veripublica/epub-test-books/issues/1008)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has srcset="image.jpg 8w" and sizes="auto", and no loading attribute. The book is srcset-width-sizes with sizes="50vw" changed to sizes="auto". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The img has no loading attribute, so its loading attribute is in the Eager state, not the Lazy state, and the img does not allow auto-sizes. auto then must not be specified. sizes is present, as a width descriptor requires. No book in the library has sizes="auto"; the valid twin, with loading="lazy" added, is img-sizes-auto-lazy.

## Question

In `content.xhtml`, an `img` has `srcset="image.jpg 8w"` and `sizes="auto"`, and no `loading` attribute. The book is `srcset-width-sizes` with `sizes="50vw"` changed to `sizes="auto"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`sizes-attributes`](https://html.spec.whatwg.org/multipage/images.html#sizes-attributes) (4.8.4.2.2 sizes attributes):

> The auto keyword may be specified in the sizes attribute of source elements and sizes attribute of img elements, if the following conditions are met. Otherwise, auto must not be specified.

> The img element referenced in either condition above allows auto-sizes.

HTML Living Standard, [`the-img-element`](https://html.spec.whatwg.org/multipage/embedded-content.html#the-img-element) (4.8.3 The img element):

> An img element allows auto-sizes if:
>
> - its loading attribute is in the Lazy state, and
> - its sizes attribute's value is "auto" (ASCII case-insensitive), or starts with "auto," (ASCII case-insensitive).

HTML Living Standard, [`lazy-loading-attributes`](https://html.spec.whatwg.org/multipage/urls-and-fetching.html#lazy-loading-attributes) (2.5.7 Lazy loading attributes):

> The attribute's missing value default and invalid value default are both the Eager state.

## Expected result

Invalid. The `img` has no `loading` attribute, so its loading attribute is in the Eager state, not the Lazy state, and the `img` does not allow auto-sizes. `auto` then must not be specified. `sizes` is present, as a width descriptor requires. No book in the library has `sizes="auto"`; the valid twin, with `loading="lazy"` added, is `img-sizes-auto-lazy`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i img-sizes-auto-eager.epub -u --advisory` | ERROR RSC-005; INVALID | `img-sizes-auto-eager.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck img-sizes-auto-eager.epub -u` | no findings; VALID | `img-sizes-auto-eager.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`srcset-width-sizes` with `sizes="50vw"` changed to `sizes="auto"`.

## History

- 2026-12-19: First version.
