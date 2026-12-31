# The five accessibility properties in an EPUB 2 book

- Book: `epub2-discovery-metadata.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-package/epub2-discovery-metadata/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: epubveri, after its review of the first 21 accessibility sets
- Issue: [#1156](https://github.com/veripublica/epub-test-books/issues/1156)
- Other clauses: EPUB Accessibility 1.1 `sec-application`, OPF 2.0.1 `Section2.2`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An EPUB 2 book has the five accessibility properties as `meta` elements with `name` and `content`. Everything else is the EPUB 2 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. EPUB 2 has no `property` attribute, and this is the way it writes such metadata. The book is a valid EPUB 2 publication.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An EPUB 2 book has the five accessibility properties as `meta` elements with `name` and `content`. Does an accessibility check accept them?

## Clause

EPUB Accessibility 1.1, [`sec-disc-package`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-package):

> EPUB publications MUST include the following accessibility metadata:

> EPUB publications SHOULD include the following [schema-org] accessibility metadata:

EPUB Accessibility 1.1, [`sec-application`](https://www.w3.org/TR/epub-a11y-11/#sec-application):

> This specification is applicable to any EPUB publication, even if the content conforms to an older version of EPUB that does not refer to this specification (e.g., EPUB 2 [opf-201]).

OPF 2.0.1, [`Section2.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.2):

> One or more optional instances of a meta element, analogous to the XHTML 1.1 meta element but applicable to the publication as a whole, may be placed within the metadata element or within the deprecated x-metadata element.

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. EPUB 2 has no `property` attribute, and this is the way it writes such metadata. The book is a valid EPUB 2 publication.

This is the near miss of `epub2-discovery-metadata-missing`. In an EPUB 3 book the same form does not count: see `discovery-metadata-epub2-form`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i epub2-discovery-metadata.epub -u --advisory` | no findings; VALID | `epub2-discovery-metadata.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck epub2-discovery-metadata.epub -u` | no findings; VALID | `epub2-discovery-metadata.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i epub2-discovery-metadata.epub -u --advisory --accessibility` | no finding | `epub2-discovery-metadata.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

The EPUB 2 template with no change: it has the five properties already.

## History

- 2026-12-31: First version.
