# Accessibility metadata only in the EPUB 2 form

- Book: `discovery-metadata-epub2-form.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-package/discovery-metadata-epub2-form/build.py`
- Origin: built here
- Expected: valid
- Accessibility: A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1144](https://github.com/veripublica/epub-test-books/issues/1144)
- Other clauses: EPUB 3.3 `pkg-legacy-support`, EPUB 3.3 `sec-epub-conf`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The five accessibility properties are written only in the EPUB 2 form, such as `<meta name="schema:accessMode" content="textual"/>`, in an EPUB 3 book. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005 expected. EPUB 3 keeps the EPUB 2 `meta` as a legacy feature that EPUB 3 reading systems do not use. The properties are therefore missing for an EPUB 3 book, and an accessibility check reports each of the five. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The five accessibility properties are written only in the EPUB 2 form, such as `<meta name="schema:accessMode" content="textual"/>`, in an EPUB 3 book. Does an accessibility check report all five as missing?

## Clause

EPUB Accessibility 1.1, [`sec-disc-package`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-package):

> EPUB publications MUST include the following accessibility metadata:

> EPUB publications SHOULD include the following [schema-org] accessibility metadata:

EPUB 3.3, [`pkg-legacy-support`](https://www.w3.org/TR/epub-33/#pkg-legacy-support):

> EPUB 3 reading systems will not use these features when presenting publications to users.

EPUB 3.3, [`sec-epub-conf`](https://www.w3.org/TR/epub-33/#sec-epub-conf):

> SHOULD conform to the accessibility requirements defined in [epub-a11y-11].

## Expected result

**EPUB: valid. Accessibility: A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005 expected.** EPUB 3 keeps the EPUB 2 `meta` as a legacy feature that EPUB 3 reading systems do not use. The properties are therefore missing for an EPUB 3 book, and an accessibility check reports each of the five. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

No sentence of EPUB Accessibility 1.1 says that the EPUB 2 form does not count in an EPUB 3 book. The result follows from the two clauses together.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i discovery-metadata-epub2-form.epub -u --advisory` | USAGE OBS-001 (7 times); VALID | `discovery-metadata-epub2-form.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck discovery-metadata-epub2-form.epub -u` | USAGE OBS-001 (7 times); VALID | `discovery-metadata-epub2-form.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i discovery-metadata-epub2-form.epub -u --advisory --accessibility` | A11Y-001, A11Y-002, A11Y-003, A11Y-004, A11Y-005 | `discovery-metadata-epub2-form.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark. The `OBS-001` messages are at usage level: they only say that an EPUB 2 feature is there.

epubcheck has no accessibility report. Every epubveri finding here is in its default output or under `-u`. None is an `--advisory` finding.

## Build

In `OEBPS/package.opf`, each of the template's `<meta property="schema:…">…</meta>` elements becomes `<meta name="schema:…" content="…"/>`, with the same values.

## History

- 2026-12-31: First version.
