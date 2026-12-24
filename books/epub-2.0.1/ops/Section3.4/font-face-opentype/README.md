# An `@font-face` rule with an OpenType font in the manifest

- Book: `font-face-opentype.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section3.4/font-face-opentype/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1037
- Issue: [#1037](https://github.com/veripublica/epub-test-books/issues/1037)
- Other clauses: OPF 2.0.1 `Section2.3.1`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The EPUB 2 template gains style.css, linked from content.xhtml, with @font-face { font-family: "Box"; src: url(fonts/box.ttf); } and p { font-family: "Box", serif; }. fonts/box.ttf is the two-glyph TrueType font from scripts/lib/minifont.py, listed in the manifest as application/vnd.ms-opentype with no fallback. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The rule uses only font-family and src, two of the six descriptors OPS 2.0.1 Section 3.4 lists, the font is in the manifest with the named media type, and a font needs no manifest fallback. The font-family property lists serif after the font, as Section 3.4 recommends. The font's OS/2 fsType is 0, so it carries no embedding restriction. No EPUB 2 book in the library has a font.

## Question

The EPUB 2 template gains `style.css`, linked from `content.xhtml`, with `@font-face { font-family: "Box"; src: url(fonts/box.ttf); }` and `p { font-family: "Box", serif; }`. `fonts/box.ttf` is the two-glyph TrueType font from `scripts/lib/minifont.py`, listed in the manifest as `application/vnd.ms-opentype` with no `fallback`. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.3.1`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3.1):

> Following from #4, above, for the purpose of fallback specification, a file with the media type application/vnd.ms-opentype that specifies an embedded OpenType font should be considered a Core Media Type, thus fallback information must not be provided for this file. The media type application/vnd.ms-opentype should be specified as the media-type value in the item of the manifest that references an OpenType font.

OPS 2.0.1, [`Section3.4`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section3.4):

> Any font files included in an OPS Publication must be included in the OPF manifest with appropriate media type (application/vnd.ms-opentype for OpenType fonts).

## Expected result

Valid. The rule uses only `font-family` and `src`, two of the six descriptors OPS 2.0.1 Section 3.4 lists, the font is in the manifest with the named media type, and a font needs no manifest fallback. The `font-family` property lists `serif` after the font, as Section 3.4 recommends. The font's OS/2 `fsType` is 0, so it carries no embedding restriction. No EPUB 2 book in the library has a font.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i font-face-opentype.epub -u --advisory` | USAGE CSS-028; VALID | `font-face-opentype.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck font-face-opentype.epub -u` | USAGE CSS-028, USAGE CSS-028; VALID | `font-face-opentype.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. USAGE CSS-028 notes the `@font-face` rule. They report the same messages.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

`OEBPS/style.css`, linked from `content.xhtml`, holds `@font-face { font-family: "Box"; src: url(fonts/box.ttf); }` and `p { font-family: "Box", serif; }`. `OEBPS/fonts/box.ttf` is the two-glyph TrueType font from `scripts/lib/minifont.py`, in the manifest as `application/vnd.ms-opentype` with no `fallback` (`font_face_book()` in `scripts/lib/opsvariants.py`).

## History

- 2026-12-19: First version.
