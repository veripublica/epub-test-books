# An `image-set()` string that names a file in the book (valid)

- Book: `image-set-string.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-iri/image-set-string/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, whose next release asks about `url()` inside `image-set()` but not about the string form
- Issue: [#1126](https://github.com/veripublica/epub-test-books/issues/1126)
- Other clauses: EPUB 3.3 `sec-manifest-elem`, CSS Images 4 `image-set-notation`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css has background-image: image-set("image.jpg" 1x). image.jpg is in the container and in the manifest. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The string stands for a URL, the file exists in the container, and the manifest lists it.

## Question

`style.css` has `background-image: image-set("image.jpg" 1x)`. `image.jpg` is in the container and in the manifest. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

EPUB 3.3, [`sec-manifest-elem`](https://www.w3.org/TR/epub-33/#sec-manifest-elem):

> With the exception of the package document, the manifest MUST list all publication resources regardless of whether they are container resources or remote resources.

What the string is: CSS Images 4, [`image-set-notation`](https://www.w3.org/TR/css-images-4/#image-set-notation):

> Each `<string>` inside image-set() represents a `<url>`.

## Expected result

Valid. The string stands for a URL, the file exists in the container, and the manifest lists it.

This is the valid twin of `image-set-string-missing` and `image-set-string-not-in-manifest`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i image-set-string.epub -u --advisory` | no findings; VALID | `image-set-string.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck image-set-string.epub -u` | USAGE OPF-097; VALID | `image-set-string.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. epubveri reports nothing. epubcheck says with USAGE OPF-097 that no content document references `image.jpg`. The style sheet does, but epubcheck does not read the string.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template with one change. `OEBPS/style.css`, linked from `content.xhtml`, holds `p { background-image: image-set("image.jpg" 1x); }`. `OEBPS/image.jpg` is in the container and in the manifest.

## History

- 2026-12-27: First version.
