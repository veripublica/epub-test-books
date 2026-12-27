# A video outside the container

- Book: `remote-video.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-resource-locations/remote-video/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1014
- Issue: [#1014](https://github.com/veripublica/epub-test-books/issues/1014)
- Other clauses: EPUB 3.3 `exempt-video`, `sec-item-resource-properties`, `sec-remote-resources`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

EPUB 3.3 lists four kinds of resource that may be hosted outside the container. remote-audio covers audio; this issue asks for a video, as remote-video in epub-3.3/resources/sec-resource-locations/. content.xhtml has \<video src="https://example.org/epub-test-books/video.mp4" controls="controls">\</video>, as remote-audio has its audio. The URL is a manifest item, video/mp4, and the content item has remote-resources. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Video is on the list. Video is an exempt resource and needs no fallback, so the book tests only the location rule. The library has no book with a video at all.

## Question

EPUB 3.3 lists four kinds of resource that may be hosted outside the container. `remote-audio` covers audio; this issue asks for a video, as `remote-video` in `epub-3.3/resources/sec-resource-locations/`. `content.xhtml` has `<video src="https://example.org/epub-test-books/video.mp4" controls="controls"></video>`, as `remote-audio` has its `audio`. The URL is a manifest item, `video/mp4`, and the content item has `remote-resources`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-resource-locations`](https://www.w3.org/TR/epub-33/#sec-resource-locations):

> EPUB creators MAY host the following types of publication resources outside the EPUB container: Audio resources. Video resources. Resources retrieved via scripting APIs (e.g., XmlHttpRequest [xhr] and Fetch [fetch]). Font resources.

EPUB 3.3, [`exempt-video`](https://www.w3.org/TR/epub-33/#exempt-video) (3.4 Exempt resources, Video):

> All video codecs referenced from the [html] video — including any child source elements — are exempt resources.

EPUB 3.3, [`sec-item-resource-properties`](https://www.w3.org/TR/epub-33/#sec-item-resource-properties):

> EPUB creators MUST set the following properties whenever a resource referenced by an item element matches their respective definitions:

EPUB 3.3, [`sec-remote-resources`](https://www.w3.org/TR/epub-33/#sec-remote-resources):

> The remote-resources property indicates that the described publication resource contains one or more internal references to other publication resources that are located outside of the EPUB container.

## Expected result

Valid. Video is on the list. Video is an exempt resource and needs no fallback, so the book tests only the location rule. The library has no book with a video at all.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i remote-video.epub -u --advisory` | no findings; VALID | `remote-video.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck remote-video.epub -u` | no findings; VALID | `remote-video.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` has `<video src="https://example.org/epub-test-books/video.mp4" controls="controls"></video>`, as `remote-audio` has its `audio`. In `OEBPS/package.opf` that URL is a manifest item (`video/mp4`), and the item of `content.xhtml` has the `remote-resources` property. The accessibility summary says the book has a video.

## History

- 2026-12-19: First version.
