# A `container.xml` `link` with no `rel`

- Book: `container-link-no-rel.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-metainf-container.xml/container-link-no-rel/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1072
- Issue: [#1072](https://github.com/veripublica/epub-test-books/issues/1072)
- Other clauses: EPUB 3.3 `sec-container.xml-link-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with \<links>\<link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/>\</links> after rootfiles in META-INF/container.xml (the valid set container-links), with one change: the link has no rel attribute. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The definition of link makes rel required, and container.xml must be valid to that definition.

## Question

The book is the EPUB 3 template with `<links><link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/></links>` after `rootfiles` in `META-INF/container.xml` (the valid set `container-links`), with one change: the `link` has no `rel` attribute. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-metainf-container.xml`](https://www.w3.org/TR/epub-33/#sec-container-metainf-container.xml):

> The contents of this file MUST be valid to the definition in this section after removing all elements and attributes from other namespaces (including all attributes and contents of such elements).

EPUB 3.3, [`sec-container.xml-link-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-link-elem):

> rel [required]

> Identifies the relationship of the resource.

## Expected result

Invalid. The definition of `link` makes `rel` required, and `container.xml` must be valid to that definition.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i container-link-no-rel.epub -u --advisory` | ERROR RSC-005; INVALID | `container-link-no-rel.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck container-link-no-rel.epub -u` | ERROR RSC-005; INVALID | `container-link-no-rel.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`container-links` with the `rel` attribute removed from the `link` (`container_links()` in `scripts/lib/ocfvariants.py`).

## History

- 2026-12-20: First version.
