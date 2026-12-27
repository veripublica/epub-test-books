# `container.xml` with two `links` elements

- Book: `container-links-twice.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container.xml-container-elem/container-links-twice/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1073
- Issue: [#1073](https://github.com/veripublica/epub-test-books/issues/1073)
- Other clauses: EPUB 3.3 `sec-container.xml-links-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with \<links>\<link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/>\</links> after rootfiles in META-INF/container.xml (the valid set container-links), with that links element written twice in a row, each holding the same one link. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The content model of container allows one links element at most. The Usage line of links says "Repeatable", which read alone would make the book valid; the specification's editor answered in w3c/epub-specs#3144 that the content model is meant and "Repeatable" is the outlier.

## Question

The book is the EPUB 3 template with `<links><link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/></links>` after `rootfiles` in `META-INF/container.xml` (the valid set `container-links`), with that `links` element written twice in a row, each holding the same one `link`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container.xml-container-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-container-elem):

> In this order:

> rootfiles [exactly one]

> links [0 or 1]

EPUB 3.3, [`sec-container.xml-links-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-links-elem):

> OPTIONAL second child of container. Repeatable.

## Expected result

Invalid. The content model of `container` allows one `links` element at most. The two sentences disagree: the Usage line of `links` says it is "Repeatable", and read that way the book is valid. EPUB 3.4 (Candidate Recommendation Draft, 18 December 2026) has the same two lines.

Asked in [w3c/epub-specs#3144](https://github.com/w3c/epub-specs/discussions/3144), the specification's editor answered that a `container` with two `links` children is not conforming: the `links` element was added for the mapping document of multiple renditions, no case was made for more than one, and "the word 'repeatable' is the outlier in the content model definition". The EPUBCheck 5.4.0 [container schema](https://github.com/w3c/epubcheck/blob/v5.4.0/src/main/resources/com/adobe/epubcheck/schema/30/ocf-container-30.rnc#L11-L28) reads it the same way: `ocf.rootfiles, ocf.links?`, with `ocf.link+` inside.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i container-links-twice.epub -u --advisory` | ERROR RSC-005; INVALID | `container-links-twice.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck container-links-twice.epub -u` | ERROR RSC-005; INVALID | `container-links-twice.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message: RSC-005 is the second `links` element, which the content model does not allow.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with `<links>` holding `<link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/>` written twice after `rootfiles` in `META-INF/container.xml` (`container_links()` with `times=2` in `scripts/lib/ocfvariants.py`).

## History

- 2026-12-20: First version.
