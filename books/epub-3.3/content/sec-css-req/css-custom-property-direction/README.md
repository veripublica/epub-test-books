# A custom property named `--direction`

- Book: `css-custom-property-direction.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-css-req/css-custom-property-direction/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #982
- Issue: [#982](https://github.com/veripublica/epub-test-books/issues/982)
- Other clauses: CSS Custom Properties for Cascading Variables Module Level 1 `defining-variables`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds p { --direction: rtl; }, a custom property whose name contains "direction". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. --direction is a custom property, and its name is not direction.

## Question

`style.css` holds `p { --direction: rtl; }`, a custom property whose name contains "direction". Does a validator accept it?

## Clause

EPUB 3.3, [`sec-css-req`](https://www.w3.org/TR/epub-33/#sec-css-req):

> It MUST NOT include the direction property [css-writing-modes-3].

> It MUST NOT include the unicode-bidi property [css-writing-modes-3].

CSS Custom Properties for Cascading Variables Module Level 1, [`defining-variables`](https://www.w3.org/TR/css-variables-1/#defining-variables) (2. Defining Custom Properties: the --* family of properties; Candidate Recommendation Snapshot, 16 June 2022):

> A custom property is any property whose name starts with two dashes (U+002D HYPHEN-MINUS), like --foo.

## Expected result

Valid. `--direction` is a custom property, and its name is not `direction`.

The sheet holds neither `direction` nor `unicode-bidi`. A custom property is a property of its own, and its value is not applied to `direction` unless a declaration uses it with `var()`, which this sheet does not.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i css-custom-property-direction.epub -u --advisory` | no findings; VALID | `css-custom-property-direction.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-custom-property-direction.epub -u` | no findings; VALID | `css-custom-property-direction.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/style.css` is added with `p { --direction: rtl; }`, and `content.xhtml` links to it, as in `css-direction`.

## History

- 2026-12-19: First version.
