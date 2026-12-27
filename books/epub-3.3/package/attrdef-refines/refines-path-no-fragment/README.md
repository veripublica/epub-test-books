# `refines` with a path to a resource, `refines="content.xhtml"`

- Book: `refines-path-no-fragment.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/attrdef-refines/refines-path-no-fragment/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1027
- Issue: [#1027](https://github.com/veripublica/epub-test-books/issues/1027)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In package.opf, the metadata gets \<meta refines="content.xhtml" property="dcterms:title">Content\</meta>: the refines names the content document by its path, with no fragment. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid, with a warning that would fit. content.xhtml is a path-relative-scheme-less-URL string, and it names a file in the container. The fragment form #content is only a SHOULD. Every refines in the library starts with #, so a checker that requires a fragment, or reads every value as an ID reference, would reject this book.

## Question

In `package.opf`, the metadata gets `<meta refines="content.xhtml" property="dcterms:title">Content</meta>`: the `refines` names the content document by its path, with no fragment. Does a validator accept it?

## Clause

EPUB 3.3, [`attrdef-refines`](https://www.w3.org/TR/epub-33/#attrdef-refines):

> EPUB creators MUST use as the value a path-relative-scheme-less-URL string, optionally followed by U+0023 (#) and a URL-fragment string that references the resource or element they are describing.

> When creating expressions about a publication resource, the refines attribute SHOULD specify a fragment identifier that references the ID [xml] of the resource's manifest entry.

## Expected result

Valid, with a warning that would fit. `content.xhtml` is a path-relative-scheme-less-URL string, and it names a file in the container. The fragment form `#content` is only a SHOULD. Every `refines` in the library starts with `#`, so a checker that requires a fragment, or reads every value as an ID reference, would reject this book.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i refines-path-no-fragment.epub -u --advisory` | WARNING RSC-017; VALID | `refines-path-no-fragment.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck refines-path-no-fragment.epub -u` | WARNING RSC-017; VALID | `refines-path-no-fragment.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages: WARNING RSC-017 says `refines` should use the fragment `#content`, the SHOULD of the clause.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The metadata gets `<meta refines="content.xhtml" property="dcterms:title">Content</meta>` (`refines_path()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-19: First version.
