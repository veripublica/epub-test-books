# A `media-overlay` attribute on a document its overlay does not reference

- Book: `media-overlay-not-referenced.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/media-overlays/sec-docs-package/media-overlay-not-referenced/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1078
- Issue: [#1078](https://github.com/veripublica/epub-test-books/issues/1078)
- Other clauses: EPUB 3.3 `sec-item-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

Start from the media overlay base that the sec-docs-package sets share (content.smil pairs p1 of content.xhtml with audio.mp3, and content.xhtml's item has media-overlay="mo"). Add a second content document, chapter.xhtml, to the container, the manifest and the spine, and give its item media-overlay="mo" as well. content.smil does not change, so it references only content.xhtml. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Section 5.6.2 says the attribute identifies "the media overlay document for the resource described by this item", which defines the overlay that corresponds to a document: the one that describes it, that is, the one that references it. mo references only content.xhtml, so it is not chapter.xhtml's overlay. Two items may name the same overlay in itself: section 9.2.1 says a media overlay document "MAY refer to more than one EPUB content document". So the only defect is that mo does not reference chapter.xhtml. The library already reads it this way: the History of body-empty, par-no-text and text-src-missing-file calls this condition "a second defect, a content document whose overlay does not refer to it (MED_013)" (#975, #1044), and the books were rebuilt to remove it.

## Question

Start from the media overlay base that the `sec-docs-package` sets share (`content.smil` pairs `p1` of `content.xhtml` with `audio.mp3`, and `content.xhtml`'s item has `media-overlay="mo"`). Add a second content document, `chapter.xhtml`, to the container, the manifest and the spine, and give its item `media-overlay="mo"` as well. `content.smil` does not change, so it references only `content.xhtml`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-docs-package`](https://www.w3.org/TR/epub-33/#sec-docs-package):

> If an EPUB content document is wholly or partially referenced by a media overlay document, then its manifest item element MUST specify a media-overlay attribute. The attribute MUST reference the ID [xml] of the manifest item for the corresponding media overlay document.

EPUB 3.3, [`sec-item-elem`](https://www.w3.org/TR/epub-33/#sec-item-elem):

> The media-overlay attribute takes an IDREF [xml] that identifies the media overlay document for the resource described by this item.

## Expected result

Invalid. Section 5.6.2 says the attribute identifies "the media overlay document for the resource described by this item", which defines the overlay that corresponds to a document: the one that describes it, that is, the one that references it. `mo` references only `content.xhtml`, so it is not `chapter.xhtml`'s overlay. Two items may name the same overlay in itself: section 9.2.1 says a media overlay document "MAY refer to more than one EPUB content document". So the only defect is that `mo` does not reference `chapter.xhtml`. The library already reads it this way: the History of `body-empty`, `par-no-text` and `text-src-missing-file` calls this condition "a second defect, a content document whose overlay does not refer to it (MED_013)" (#975, #1044), and the books were rebuilt to remove it.

The other reading lets the second sentence of the clause govern only the attributes the first sentence requires, on documents an overlay references, or takes "corresponding" as whichever overlay the attribute names; on it, the book is valid. `media-overlay-unknown-id` names no manifest item at all, which is a different check.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i media-overlay-not-referenced.epub -u --advisory` | ERROR MED_013; INVALID | `media-overlay-not-referenced.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck media-overlay-not-referenced.epub -u` | ERROR MED_013; INVALID | `media-overlay-not-referenced.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message. MED_013 is the overlay named by `chapter.xhtml`'s item that does not refer to `chapter.xhtml`.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template with one media overlay: `content.smil` pairs the paragraph `p1` of `content.xhtml` with `audio.mp3`, three seconds of silent MP3, from 0:00:00 to 0:00:03, and its `body` has `epub:textref="content.xhtml"`. `content.xhtml`'s manifest item has `media-overlay="mo"`, and the package gives the overlay's duration and the total, both `0:00:03`. `audio.mp3` comes from `silent_mp3()` in `scripts/lib/minimedia.py`. Then: `chapter.xhtml`, a content document with one paragraph, is added to the manifest and to the spine after `content.xhtml`, and its manifest item has `media-overlay="mo"` too.

## History

- 2026-12-20: First version.
