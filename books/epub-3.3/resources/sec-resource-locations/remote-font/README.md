# A font outside the container

- Book: `remote-font.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-resource-locations/remote-font/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1013
- Issue: [#1013](https://github.com/veripublica/epub-test-books/issues/1013)
- Other clauses: EPUB 3.3 `sec-item-resource-properties`, `sec-remote-resources`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

EPUB 3.3 lists four kinds of resource that may be hosted outside the container. remote-audio covers audio; this issue asks for a font, as remote-font in epub-3.3/resources/sec-resource-locations/. style.css, linked from content.xhtml, holds @font-face { font-family: "Mini"; src: url(https://example.org/epub-test-books/mini.woff2); } and p { font-family: "Mini", serif; }, as in data-url-font-face with the data URL replaced. The font URL is a manifest item, font/woff2, and the style sheet's item has the remote-resources property. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Fonts are on the list. The reference to the font sits in the style sheet, so the style sheet is the resource the property describes, and remote-resources goes on its item, not on content.xhtml's. The library has no book with a remote font.

## Question

EPUB 3.3 lists four kinds of resource that may be hosted outside the container. `remote-audio` covers audio; this issue asks for a font, as `remote-font` in `epub-3.3/resources/sec-resource-locations/`. `style.css`, linked from `content.xhtml`, holds `@font-face { font-family: "Mini"; src: url(https://example.org/epub-test-books/mini.woff2); }` and `p { font-family: "Mini", serif; }`, as in `data-url-font-face` with the data URL replaced. The font URL is a manifest item, `font/woff2`, and the style sheet's item has the `remote-resources` property. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-resource-locations`](https://www.w3.org/TR/epub-33/#sec-resource-locations):

> EPUB creators MAY host the following types of publication resources outside the EPUB container: Audio resources. Video resources. Resources retrieved via scripting APIs (e.g., XmlHttpRequest [xhr] and Fetch [fetch]). Font resources.

EPUB 3.3, [`sec-item-resource-properties`](https://www.w3.org/TR/epub-33/#sec-item-resource-properties):

> EPUB creators MUST set the following properties whenever a resource referenced by an item element matches their respective definitions:

EPUB 3.3, [`sec-remote-resources`](https://www.w3.org/TR/epub-33/#sec-remote-resources):

> The remote-resources property indicates that the described publication resource contains one or more internal references to other publication resources that are located outside of the EPUB container.

## Expected result

Valid. Fonts are on the list. The reference to the font sits in the style sheet, so the style sheet is the resource the property describes, and `remote-resources` goes on its item, not on `content.xhtml`'s. The library has no book with a remote font.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i remote-font.epub -u --advisory` | USAGE CSS-028; VALID | `remote-font.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck remote-font.epub -u` | USAGE CSS-028, USAGE CSS-028; VALID | `remote-font.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. USAGE CSS-028 notes the `@font-face` rule. They report the same messages.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

`OEBPS/style.css`, linked from `content.xhtml`, holds `@font-face { font-family: "Mini"; src: url(https://example.org/epub-test-books/mini.woff2); }` and `p { font-family: "Mini", serif; }`. In `OEBPS/package.opf` the font URL is a manifest item (`font/woff2`), and the item of `style.css` has the `remote-resources` property.

## History

- 2026-12-19: First version.
