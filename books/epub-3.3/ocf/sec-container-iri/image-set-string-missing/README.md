# An `image-set()` string that names a missing file

- Book: `image-set-string-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-iri/image-set-string-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, whose next release asks about `url()` inside `image-set()` but not about the string form
- Issue: [#1123](https://github.com/veripublica/epub-test-books/issues/1123)
- Other clauses: CSS Images 4 `image-set-notation`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css has background-image: image-set("missing.png" 1x). missing.png is not in the container and not in the manifest. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The string stands for a URL, and parsed it gives the content URL of no file in the container.

## Question

`style.css` has `background-image: image-set("missing.png" 1x)`. `missing.png` is not in the container and not in the manifest. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

What the string is: CSS Images 4, [`image-set-notation`](https://www.w3.org/TR/css-images-4/#image-set-notation):

> Each `<string>` inside image-set() represents a `<url>`.

## Expected result

Invalid. The string stands for a URL, and parsed it gives the content URL of no file in the container.

`image-set-string` is the valid twin.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i image-set-string-missing.epub -u --advisory` | ERROR RSC-007; INVALID | `image-set-string-missing.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck image-set-string-missing.epub -u` | no findings; VALID | `image-set-string-missing.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-007 is the missing file that the string names. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue for the string form; [w3c/epubcheck#1743](https://github.com/w3c/epubcheck/issues/1743) is about `url()` inside `image-set()`.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.62.0 gave no finding here and called this book VALID. 0.63.0 is the first release with the fix.

## Build

The EPUB 3 template with one change. `OEBPS/style.css`, linked from `content.xhtml`, holds `p { background-image: image-set("missing.png" 1x); }`.

## History

- 2026-12-27: First version.
