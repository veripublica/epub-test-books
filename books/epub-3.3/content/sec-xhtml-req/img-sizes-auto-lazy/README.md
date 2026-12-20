# An `img` with `sizes="auto"` and `loading="lazy"`

- Book: `img-sizes-auto-lazy.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/img-sizes-auto-lazy/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1007
- Issue: [#1007](https://github.com/veripublica/epub-test-books/issues/1007)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has srcset="image.jpg 8w", sizes="auto" and loading="lazy". The book is srcset-width-sizes with sizes="50vw" changed to sizes="auto" and loading="lazy" added. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. auto alone is a valid source size list, and with loading="lazy" the img allows auto-sizes, so auto may be specified. A checker that reads sizes with a grammar that predates auto rejects it. No book in the library has sizes="auto"; the same img without loading="lazy" is the invalid twin, img-sizes-auto-eager.

## Question

In `content.xhtml`, an `img` has `srcset="image.jpg 8w"`, `sizes="auto"` and `loading="lazy"`. The book is `srcset-width-sizes` with `sizes="50vw"` changed to `sizes="auto"` and `loading="lazy"` added. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`sizes-attributes`](https://html.spec.whatwg.org/multipage/images.html#sizes-attributes) (4.8.4.2.2 sizes attributes):

> If present, the value must be a valid source size list.

> `<source-size-list> = auto | [ auto , ]? [ <source-size># , ]? <source-size-value>`

> The auto keyword may be specified in the sizes attribute of source elements and sizes attribute of img elements, if the following conditions are met. Otherwise, auto must not be specified.

> The img element referenced in either condition above allows auto-sizes.

HTML Living Standard, [`the-img-element`](https://html.spec.whatwg.org/multipage/embedded-content.html#the-img-element) (4.8.3 The img element):

> An img element allows auto-sizes if:
>
> - its loading attribute is in the Lazy state, and
> - its sizes attribute's value is "auto" (ASCII case-insensitive), or starts with "auto," (ASCII case-insensitive).

## Expected result

Valid. `auto` alone is a valid source size list, and with `loading="lazy"` the `img` allows auto-sizes, so `auto` may be specified. A checker that reads `sizes` with a grammar that predates `auto` rejects it. No book in the library has `sizes="auto"`; the same `img` without `loading="lazy"` is the invalid twin, `img-sizes-auto-eager`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i img-sizes-auto-lazy.epub -u --advisory` | no findings; VALID | `img-sizes-auto-lazy.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck img-sizes-auto-lazy.epub -u` | no findings; VALID | `img-sizes-auto-lazy.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`srcset-width-sizes` with `sizes="50vw"` changed to `sizes="auto"` and `loading="lazy"` added.

## History

- 2026-12-19: First version.
