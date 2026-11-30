# A viewport ending in a separator (invalid)

- Book: `viewport-trailing-separator.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/layout/app-viewport-meta-syntax/viewport-trailing-separator/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: the maintainer, after the viewport syntax sets and w3c/epub-specs#3131
- Issue: [#723](https://github.com/veripublica/epub-test-books/issues/723)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The viewport of content.xhtml is width=1200, height=600, with a trailing comma. Everything else is the fixed-layout form of the EPUB 3 template (rendition:layout set to pre-paginated, and a viewport of width=1200, height=600 in each document), which raises no finding.

Expected result: Invalid. The last `,` is a `sep`, and the grammar puts a property after every `sep`. That property would have an empty name, and a name may not be empty.

## Question

The viewport of `content.xhtml` is `width=1200, height=600,`. Does a validator reject it?

## Clause

EPUB 3.3, [`app-viewport-meta-syntax`](https://www.w3.org/TR/epub-33/#app-viewport-meta-syntax) (F.2 Syntax):

> viewport = property, { sep, property } ; property = name, [ assign, value ] ; name = ? character data ? ; value = ? character data ? ; sep = sep-char, { sep-char } ; sep-char = ( ";" | "," | space ) ; assign = [ space ], "=", [ space ] ; space = #x20 ;

> The only restriction on property names and values is that they MUST NOT contain separator characters or the assignment character.

> The authoring requirements in this section apply after whitespace normalization [xml] (i.e., after a reading system strips leading and trailing whitespace and compacts all instances of multiple whitespace within the attribute to single spaces).

## Expected result

Invalid. Whitespace normalization leaves `width=1200, height=600,` as it is. By the grammar, every `sep` is followed by a `property`, so the final `,` needs a property after it, and that property would have an empty `name`. The grammar alone does not say whether `? character data ?` may be empty. Asked in [w3c/epub-specs#3131](https://github.com/w3c/epub-specs/issues/3131); Ivan Herman (W3C) answered there that it may not: "It may not be empty."

The grammar is the same in EPUB 3.4 (C.2), so this set has no EPUB 3.4 twin.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.51.2 | `epubveri -i viewport-trailing-separator.epub -u --advisory` | ERROR HTM-047; INVALID | `viewport-trailing-separator.epubveri-0.51.2.txt` |
| epubcheck 5.4.0 | `epubcheck viewport-trailing-separator.epub -u` | ERROR HTM-047; INVALID | `viewport-trailing-separator.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The fixed-layout form of the template (`scripts/lib/layoutvariants.py`: `rendition:layout` `pre-paginated` in the metadata, `<meta name="viewport" content="width=1200, height=600"/>` in `about.xhtml` and `content.xhtml`), with the viewport in `content.xhtml` set to `content="width=1200, height=600,"`.

## History

- 2026-11-30: First version.
