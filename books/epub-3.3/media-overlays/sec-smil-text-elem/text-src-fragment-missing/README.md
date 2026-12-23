# A `text` src whose fragment names no element (valid)

- Book: `text-src-fragment-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/media-overlays/sec-smil-text-elem/text-src-fragment-missing/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: intended; epubcheck: intended
- Asked for by: paskal, in #1081
- Issue: [#1081](https://github.com/veripublica/epub-test-books/issues/1081)
- Other clauses: EPUB 3.3 `sec-media-overlays-fragids`; EPUB 3.3 `sec-container-iri`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with one media overlay: content.smil pairs the paragraph p1 of content.xhtml with audio.mp3, three seconds of silent MP3, from 0:00:00 to 0:00:03. content.xhtml's manifest item has media-overlay="mo", and the package gives the overlay's duration and the total, both 0:00:03. In this set: In content.smil, text has src="content.xhtml#nope". content.xhtml has no element with the ID nope.

Expected result: Valid. The value has the form the specification asks for, and content.xhtml exists. That the fragment should name an element by its ID is a SHOULD, so a tool may warn, but the book conforms.

## Question

In `content.smil`, `text` has `src="content.xhtml#nope"`. `content.xhtml` has no element with the ID `nope`. Does a validator accept the book?

## Clause

EPUB 3.3, [`sec-smil-text-elem`](https://www.w3.org/TR/epub-33/#sec-smil-text-elem):

> The text element references an element in an EPUB content document.

> Refers to the associated EPUB content document and, optionally, identifies a specific part of it. The value MUST be a path-relative-scheme-less-URL string, optionally followed by U+0023 (#) and a URL-fragment string.

EPUB 3.3, [`sec-media-overlays-fragids`](https://www.w3.org/TR/epub-33/#sec-media-overlays-fragids):

> For XHTML and SVG content documents, the URL-fragment string SHOULD be a reference to a specific element via its ID, or an SVG Fragment Identifier [svg], respectively.

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.


## Expected result

Valid. The value has the required form, and `content.xhtml` exists. The MUST is about the form of the value, not about what the fragment names. The only text on the fragment's target is a SHOULD, so a checker may warn, and the book still conforms.

Read literally, the container sentence of EPUB 3.3 would fail every relative URL that has a fragment. This library compares the URLs without the fragment, as EPUB 3.4 words it ("with exclude fragments set to true"; Candidate Recommendation Draft, 18 December 2026).

The first sentence of the section, "The text element references an element in an EPUB content document", could be read as a requirement, and the book would then be invalid. This was asked in [w3c/epub-specs#3145](https://github.com/w3c/epub-specs/discussions/3145). The [answer](https://github.com/w3c/epub-specs/discussions/3145#discussioncomment-20569062) reads that sentence as a description of the element's purpose and the book as conforming, and has the [agreement](https://github.com/w3c/epub-specs/discussions/3145#discussioncomment-20585029) of the Working Group's staff contact. The specification's editor [added](https://github.com/w3c/epub-specs/discussions/3145#discussioncomment-20596730) that a validator is still right to report broken references, without naming a rule that forbids them.

`text-src-no-fragment` (valid) leaves the fragment out, and `text-src-missing-file` (invalid) names a file that does not exist.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i text-src-fragment-missing.epub -u --advisory` | ERROR RSC-012; INVALID | `text-src-fragment-missing.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck text-src-fragment-missing.epub -u` | ERROR RSC-012; INVALID | `text-src-fragment-missing.epubcheck-5.4.0.txt` |

Neither agrees with the expected result. Both report the same message: RSC-012 is the fragment that names no element. A broken reference is worth reporting, but no rule in the specification makes it an error.

- **epubveri: intended.** It follows epubcheck here.
- **epubcheck: intended.** The check goes further than the specification on purpose. In [w3c/epub-specs#3145](https://github.com/w3c/epub-specs/discussions/3145#discussioncomment-20596730) the specification's editor expects that it is "providing validation that publishers/vendors want", and does not think that everything epubcheck checks needs a requirement in the specification.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The book is the EPUB 3 template with one media overlay: `content.smil` pairs the paragraph `p1` of `content.xhtml` with `audio.mp3`, three seconds of silent MP3, from 0:00:00 to 0:00:03. `content.xhtml`'s manifest item has `media-overlay="mo"`, and the package gives the overlay's duration and the total, both `0:00:03`. `audio.mp3` comes from `silent_mp3()` in `scripts/lib/minimedia.py`. Then: In `content.smil`, `text` has `src="content.xhtml#nope"`.

## History

- 2026-12-23: First version.
