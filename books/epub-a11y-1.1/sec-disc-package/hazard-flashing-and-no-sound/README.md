# `accessibilityHazard` with `flashing` and `noSoundHazard`

- Book: `hazard-flashing-and-no-sound.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-disc-package/hazard-flashing-and-no-sound/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1178](https://github.com/veripublica/epub-test-books/issues/1178)
- Other clauses: EPUB Accessibility 1.1 `sec-disc-package`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The metadata has `schema:accessibilityHazard` with `flashing` and with `noSoundHazard`. They speak of two different hazards. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. The two values do not contradict each other, and the vocabulary does not forbid the pair. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The metadata has `schema:accessibilityHazard` with `flashing` and with `noSoundHazard`. They speak of two different hazards. Does an accessibility check leave them alone?

## Clause

Accessibility Properties for Discoverability Vocabulary 1.2, [`flashing`](https://www.w3.org/community/reports/a11y-discov-vocab/CG-FINAL-vocabulary-20261210/#flashing):

> The flashing value must not be set when any of the noFlashingHazard, unknownFlashingHazard, none, or unknown values is set.

EPUB Accessibility 1.1, [`sec-disc-package`](https://www.w3.org/TR/epub-a11y-11/#sec-disc-package):

> EPUB publications MUST include the following accessibility metadata:

> accessibilityHazard — any potential hazards that the content presents (e.g., flashing, motion simulation, sound).

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. The two values do not contradict each other, and the vocabulary does not forbid the pair. The book is a valid EPUB.

This is the near miss of `hazard-flashing-and-no-flashing`. The values are test data: nothing in this book flashes.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i hazard-flashing-and-no-sound.epub -u --advisory` | no findings; VALID | `hazard-flashing-and-no-sound.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck hazard-flashing-and-no-sound.epub -u` | no findings; VALID | `hazard-flashing-and-no-sound.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i hazard-flashing-and-no-sound.epub -u --advisory --accessibility` | no finding | `hazard-flashing-and-no-sound.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

In `OEBPS/package.opf`, two `schema:accessibilityHazard` elements, `flashing` and `noSoundHazard`, take the place of the template's `none`.

## History

- 2026-12-31: First version.
