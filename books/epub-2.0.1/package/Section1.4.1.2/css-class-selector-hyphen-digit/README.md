# An EPUB 2 stylesheet with a class selector that is not an identifier, `p.-1`

- Book: `css-class-selector-hyphen-digit.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.4.1.2/css-class-selector-hyphen-digit/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for places where it still follows epubcheck instead of the specification
- Issue: [#1107](https://github.com/veripublica/epub-test-books/issues/1107)
- Other clauses: OPS 2.0.1 `Section1.3.7`, CSS2 `valid-style-sheet`, CSS2 `value-def-identifier`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds p.-1 { margin: 0; }. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A class in a selector is an identifier, and in CSS2 an identifier cannot start with a hyphen. -1 does, so the style sheet does not follow the grammar of CSS2.

## Question

`style.css` holds `p.-1 { margin: 0; }`. Does a validator reject the book?

## Clause

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> each file whose manifest entry identifies it as being in one of the OPS Core Media Types conforms as defined for those MIME media types; and

OPS 2.0.1, [`Section1.3.7`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.7):

> | text/css | CSS 2.0 | Used for OPS CSS-subset style sheets |

CSS2, [`valid-style-sheet`](https://www.w3.org/TR/1998/REC-CSS2-19980512/conform.html#valid-style-sheet):

> A valid CSS2 style sheet must be written according to the grammar of CSS2.

CSS2, [`value-def-identifier`](https://www.w3.org/TR/1998/REC-CSS2-19980512/syndata.html#value-def-identifier):

> In CSS2, identifiers (including element names, classes, and IDs in selectors) can contain only the characters [A-Za-z0-9] and ISO 10646 characters 161 and higher, plus the hyphen (-); they cannot start with a hyphen or a digit.

## Expected result

Invalid. A class in a selector is an identifier, and in CSS2 an identifier cannot start with a hyphen. `-1` does, so the style sheet does not follow the grammar of CSS2.

CSS 2.1 allows a hyphen first, but not a hyphen followed by a digit, so the value is wrong there too. The edition quoted is the Recommendation of 12 May 1998, the one OPS 2.0.1 names.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i css-class-selector-hyphen-digit.epub -u --advisory` | ERROR CSS-008; INVALID | `css-class-selector-hyphen-digit.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-class-selector-hyphen-digit.epub -u` | no findings; VALID | `css-class-selector-hyphen-digit.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: CSS-008 is the class selector that is no CSS2 identifier. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.62.0 gave only the advice ADV-012 and called this book VALID. 0.63.0 is the first release with the fix.

## Build

`OEBPS/style.css` holds `p.-1 { margin: 0; }`, and `content.xhtml` links it.

## History

- 2026-12-27: First version.
