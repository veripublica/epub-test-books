# An `@font-face` rule with `unicode-range`, a descriptor OPS does not list

- Book: `font-face-unicode-range.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section3.4/font-face-unicode-range/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1038
- Issue: [#1038](https://github.com/veripublica/epub-test-books/issues/1038)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book of font-face-opentype (@font-face { font-family: "Box"; src: url(fonts/box.ttf); }), with unicode-range: U+0020; added to the rule. unicode-range is a CSS2 descriptor (CSS2 Recommendation, 12 May 1998, section 15.3.3) and covers the one character the font maps. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. unicode-range is not on the list, and OPS 2.0.1 uses "must not" in the RFC 2119 sense (Section 1.4). The stylesheet is valid CSS2, so a checker that only checks the CSS2 grammar and descriptor names accepts it. The library's @font-face sets (direction-in-font-face, font-face-ui-serif, data-url-font-face) are all EPUB 3, where no such list exists.

## Question

The book of `font-face-opentype` (`@font-face { font-family: "Box"; src: url(fonts/box.ttf); }`), with `unicode-range: U+0020;` added to the rule. `unicode-range` is a CSS2 descriptor ([CSS2 Recommendation, 12 May 1998, section 15.3.3](https://www.w3.org/TR/1998/REC-CSS2-19980512/fonts.html#dataqual)) and covers the one character the font maps. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section3.4`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section3.4):

> To provide authors with control over the appearance of the text, OPS supports the CSS2 font-face at-rule (@font-face). See section 15.3.1 of the CSS2 Recommendation. The following font descriptors must be supported:
>
> - font-family
> - font-style
> - font-variant
> - font-weight
> - font-size
> - src
>
> For portability, authors must not use any other descriptors.

## Expected result

Invalid. `unicode-range` is not on the list, and OPS 2.0.1 uses "must not" in the RFC 2119 sense (Section 1.4). The stylesheet is valid CSS2, so a checker that only checks the CSS2 grammar and descriptor names accepts it. The library's `@font-face` sets (`direction-in-font-face`, `font-face-ui-serif`, `data-url-font-face`) are all EPUB 3, where no such list exists.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i font-face-unicode-range.epub -u --advisory` | ERROR SPEC-012, USAGE CSS-028; INVALID | `font-face-unicode-range.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck font-face-unicode-range.epub -u` | USAGE CSS-028, USAGE CSS-028, USAGE CSS-028; VALID | `font-face-unicode-range.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: SPEC-012 is a descriptor OPS 2.0.1 does not allow. epubcheck does not: it reports only USAGE CSS-028, a note that the sheet has an `@font-face` rule, which epubveri gives too.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output, except USAGE CSS-028, which needs `-u`. None is an `--advisory` finding.

epubveri 0.59.0 gave only USAGE CSS-028 here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

`font-face-opentype` with `unicode-range: U+0020;` added to the `@font-face` rule.

## History

- 2026-12-19: First version.
