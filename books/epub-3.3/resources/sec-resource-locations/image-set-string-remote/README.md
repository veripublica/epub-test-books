# An `image-set()` string that names a remote image

- Book: `image-set-string-remote.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-resource-locations/image-set-string-remote/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, whose next release asks about `url()` inside `image-set()` but not about the string form
- Issue: [#1125](https://github.com/veripublica/epub-test-books/issues/1125)
- Other clauses: CSS Images 4 `image-set-notation`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css has background-image: image-set("https://example.org/epub-test-books/image.jpg" 1x). The manifest lists the image, and the style sheet's item has the remote-resources property. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The string stands for a URL, and images are not among the types that may be outside the container.

## Question

`style.css` has `background-image: image-set("https://example.org/epub-test-books/image.jpg" 1x)`. The manifest lists the image, and the style sheet's item has the `remote-resources` property. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-resource-locations`](https://www.w3.org/TR/epub-33/#sec-resource-locations):

> EPUB creators MUST store all other resources within the EPUB container.

What the string is: CSS Images 4, [`image-set-notation`](https://www.w3.org/TR/css-images-4/#image-set-notation):

> Each `<string>` inside image-set() represents a `<url>`.

## Expected result

Invalid. The string stands for a URL, and images are not among the types that may be outside the container.

`remote-image` (invalid) is the same fault in an `img`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i image-set-string-remote.epub -u --advisory` | ERROR RSC-006, WARNING OPF-018, USAGE OPF-097; INVALID | `image-set-string-remote.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck image-set-string-remote.epub -u` | WARNING OPF-018, ERROR RSC-006, USAGE OPF-097; INVALID | `image-set-string-remote.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report the remote image at its manifest item. WARNING OPF-018 and USAGE OPF-097 say that nothing uses a remote resource; the style sheet does, but neither tool reads the string.

Every epubveri finding here is in its default output, except the USAGE message, which needs `-u`. None is an `--advisory` finding.

## Build

The EPUB 3 template with one change. `OEBPS/style.css`, linked from `content.xhtml`, holds `p { background-image: image-set("https://example.org/epub-test-books/image.jpg" 1x); }`. The manifest has an `item` with that URL and `image/jpeg`, and the `style.css` item has `properties="remote-resources"`.

## History

- 2026-12-27: First version.
