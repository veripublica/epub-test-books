# A data URL with its scheme in capitals, `DATA:` (valid)

- Book: `data-url-uppercase-scheme.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-data-urls/data-url-uppercase-scheme/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#926](https://github.com/veripublica/epub-test-books/issues/926)
- Other clauses: URL Standard `url-writing`; URL Standard `scheme-start-state`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An img element has a data URL holding a JPEG, with the scheme written DATA:. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. A scheme may be written in capitals, and the URL parser lowercases it, so DATA: is the data: scheme. The data URL holds a JPEG, a core media type, in an img element, which is none of the places where EPUB 3.3 forbids data URLs. The same image with data: in lower case: see epub-3.3/resources/sec-data-urls/data-url-img-core.

## Question

An `img` element has a data URL holding a JPEG, with the scheme written `DATA:`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-data-urls`](https://www.w3.org/TR/epub-33/#sec-data-urls):

> EPUB creators MUST therefore encode data URLs as core media type resources or provide a fallback using the intrinsic fallback mechanisms of the host format.

URL Standard, [`url-writing`](https://url.spec.whatwg.org/#url-writing) (4.3. URL writing; checked 2026-12-08):

> A URL-scheme string must be one ASCII alpha, followed by zero or more of ASCII alphanumeric, U+002B (+), U+002D (-), and U+002E (.).

URL Standard, [`scheme-start-state`](https://url.spec.whatwg.org/#scheme-start-state) (4.4. URL parsing; checked 2026-12-08):

> If c is an ASCII alpha, append c, lowercased, to buffer, and set state to scheme state.

## Expected result

Valid. A scheme may be written in capitals, and the URL parser lowercases it, so `DATA:` is the `data:` scheme. The data URL holds a JPEG, a core media type, in an `img` element, which is none of the places where EPUB 3.3 forbids data URLs. The same image with `data:` in lower case: see `epub-3.3/resources/sec-data-urls/data-url-img-core`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i data-url-uppercase-scheme.epub -u --advisory` | no findings; VALID | `data-url-uppercase-scheme.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck data-url-uppercase-scheme.epub -u` | no findings; VALID | `data-url-uppercase-scheme.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, an `img` has a data URL holding a generated JPEG, with the scheme written `DATA:`.

## History

- 2026-12-08: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
