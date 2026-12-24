# A media overlay document in ISO-8859-1

- Book: `smil-iso-8859-1.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-xml-constraints/smil-iso-8859-1/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1065
- Issue: [#1065](https://github.com/veripublica/epub-test-books/issues/1065)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

It is the media overlay base of the sec-smil-* sets (content.smil pairs p1 of content.xhtml with three seconds of silent MP3), with content.smil written in ISO-8859-1. Its XML declaration says encoding="ISO-8859-1", and it holds one non-ASCII character, an é in a comment. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. application/smil+xml is an XML-based media type, and ISO-8859-1 is neither UTF-8 nor UTF-16. xml-iso-8859-1 makes the same change to content.xhtml. Every media overlay document in the library is UTF-8.

## Question

It is the media overlay base of the `sec-smil-*` sets (`content.smil` pairs `p1` of `content.xhtml` with three seconds of silent MP3), with `content.smil` written in ISO-8859-1. Its XML declaration says `encoding="ISO-8859-1"`, and it holds one non-ASCII character, an `é` in a comment. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xml-constraints`](https://www.w3.org/TR/epub-33/#sec-xml-constraints):

> Any publication resource that is an XML-based media type [rfc2046]:

> MUST be encoded in UTF-8 or UTF-16 [unicode], with UTF-8 as the RECOMMENDED encoding.

## Expected result

Invalid. `application/smil+xml` is an XML-based media type, and ISO-8859-1 is neither UTF-8 nor UTF-16. `xml-iso-8859-1` makes the same change to `content.xhtml`. Every media overlay document in the library is UTF-8.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i smil-iso-8859-1.epub -u --advisory` | ERROR RSC-028; INVALID | `smil-iso-8859-1.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck smil-iso-8859-1.epub -u` | ERROR RSC-028; INVALID | `smil-iso-8859-1.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message, RSC-028. epubveri's wording says EPUB requires UTF-8; section 3.9 also allows UTF-16, which does not change the verdict here.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The book is the EPUB 3 template with one media overlay: `content.smil` pairs the paragraph `p1` of `content.xhtml` with `audio.mp3`, three seconds of silent MP3 from `silent_mp3()` in `scripts/lib/minimedia.py`. `content.xhtml`'s manifest item has `media-overlay="mo"`, and the package gives the overlay's duration and the total, both `0:00:03`. `content.smil` starts with `<?xml version="1.0" encoding="ISO-8859-1"?>`, holds the comment `<!-- Café -->`, and is written in ISO-8859-1, so the `é` is the one byte E9.

## History

- 2026-12-20: First version.
