# An `image-set()` string that names a file missing from the manifest

- Book: `image-set-string-not-in-manifest.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-manifest-elem/image-set-string-not-in-manifest/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, whose next release asks about `url()` inside `image-set()` but not about the string form
- Issue: [#1124](https://github.com/veripublica/epub-test-books/issues/1124)
- Other clauses: CSS Images 4 `image-set-notation`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css has background-image: image-set("image.jpg" 1x). image.jpg is in the container, but the manifest does not list it. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The string stands for a URL, so the style sheet uses the image, which makes it a publication resource, and the manifest does not list it.

## Question

`style.css` has `background-image: image-set("image.jpg" 1x)`. `image.jpg` is in the container, but the manifest does not list it. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-manifest-elem`](https://www.w3.org/TR/epub-33/#sec-manifest-elem):

> With the exception of the package document, the manifest MUST list all publication resources regardless of whether they are container resources or remote resources.

What the string is: CSS Images 4, [`image-set-notation`](https://www.w3.org/TR/css-images-4/#image-set-notation):

> Each `<string>` inside image-set() represents a `<url>`.

## Expected result

Invalid. The string stands for a URL, so the style sheet uses the image, which makes it a publication resource, and the manifest does not list it.

`image-set-string` is the valid twin.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i image-set-string-not-in-manifest.epub -u --advisory` | ERROR RSC-008, USAGE OPF-003; INVALID | `image-set-string-not-in-manifest.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck image-set-string-not-in-manifest.epub -u` | USAGE OPF-003; VALID | `image-set-string-not-in-manifest.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-008 is the file that the string names and the manifest does not list. epubcheck does not: USAGE OPF-003 says that the container holds a file the manifest does not list, but not that the style sheet uses it.

- **epubcheck: missed.** No upstream issue for the string form; [w3c/epubcheck#1743](https://github.com/w3c/epubcheck/issues/1743) is about `url()` inside `image-set()`.

The epubveri USAGE message here needs `-u`. None is an `--advisory` finding.

epubveri 0.62.0 gave only USAGE OPF-003 and called this book VALID. 0.63.0 is the first release with the fix.

## Build

The EPUB 3 template with one change. `OEBPS/style.css`, linked from `content.xhtml`, holds `p { background-image: image-set("image.jpg" 1x); }`. `OEBPS/image.jpg` is added to the container only.

## History

- 2026-12-27: First version.
