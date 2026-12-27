# An SVG `cursor` attribute that names a missing file

- Book: `svg-cursor-file-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-iri/svg-cursor-file-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, for the SVG attributes that name a file, which its next release checks
- Issue: [#1097](https://github.com/veripublica/epub-test-books/issues/1097)
- Other clauses: CSS Basic User Interface 3 `cursor`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an inline SVG rect has cursor="url(missing.svg), pointer". missing.svg is not in the container and not in the manifest. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The value holds a relative URL, and parsed it gives the content URL of no file in the container.

## Question

In `content.xhtml`, an inline SVG `rect` has `cursor="url(missing.svg), pointer"`. `missing.svg` is not in the container and not in the manifest. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

What the attribute names: CSS Basic User Interface 3, [`cursor`](https://www.w3.org/TR/css-ui-3/#cursor):

> The user agent retrieves the cursor from the resource designated by the URL.

## Expected result

Invalid. The value holds a relative URL, and parsed it gives the content URL of no file in the container.

`url-to-missing-file` (invalid) is the same fault in a link. The keyword `pointer` is the fallback the property's grammar asks for; it does not make the file optional.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i svg-cursor-file-missing.epub -u --advisory` | no findings; VALID | `svg-cursor-file-missing.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-cursor-file-missing.epub -u` | no findings; VALID | `svg-cursor-file-missing.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report nothing.

- **epubveri: missed.** It is corrected after 0.62.0 ([veripublica/epubveri@efac7a8](https://github.com/veripublica/epubveri/commit/efac7a8)), in no release yet.
- **epubcheck: missed.** No upstream issue.

## Build

`OEBPS/content.xhtml` holds an inline SVG with `<rect cursor="url(missing.svg), pointer" width="40" height="40" fill="gray"/>`. The content item has the `svg` property.

## History

- 2026-12-27: First version.
