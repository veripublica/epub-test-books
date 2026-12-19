# A linked XHTML document in the manifest but not in the spine

- Book: `linked-not-in-spine.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.4/linked-not-in-spine/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #999
- Issue: [#999](https://github.com/veripublica/epub-test-books/issues/999)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

OEBPS/extra.xhtml is added to the manifest only, with no itemref, and content.xhtml links to it. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. extra.xhtml is in the manifest and reachable by a hypertext link from content.xhtml, so it must be in the spine, and it is not. It is the EPUB 2 counterpart of books/epub-3.3/package/sec-spine-elem/hyperlinked-not-in-spine, built the same way. No EPUB 2 set cites this sentence; link-fragment-not-in-manifest tests a linked file missing from the manifest, not from the spine.

## Question

`OEBPS/extra.xhtml` is added to the manifest only, with no `itemref`, and `content.xhtml` links to it. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.4`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4):

> All OPS Content Documents that are part of the publication (i.e. are listed in the manifest) which are potentially reachable by any reference mechanism allowed in this specification must be included in the spine. Such reference mechanisms include, as a partial list, hypertext links within OPS Content Documents, and references by the NCX, Tours and Guide.

## Expected result

Invalid. `extra.xhtml` is in the manifest and reachable by a hypertext link from `content.xhtml`, so it must be in the spine, and it is not. It is the EPUB 2 counterpart of `books/epub-3.3/package/sec-spine-elem/hyperlinked-not-in-spine`, built the same way. No EPUB 2 set cites this sentence; `link-fragment-not-in-manifest` tests a linked file missing from the manifest, not from the spine.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i linked-not-in-spine.epub -u --advisory` | ERROR RSC-011, USAGE ADV-010; INVALID | `linked-not-in-spine.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck linked-not-in-spine.epub -u` | ERROR RSC-011; INVALID | `linked-not-in-spine.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

USAGE ADV-010 says no document loads `extra.xhtml`; a hyperlink is not a load, so it sees the same file from another side. It does not change the verdict.

Every epubveri finding here is in its default output, except USAGE ADV-010, which is an `--advisory` finding.

## Build

`OEBPS/extra.xhtml` ("An extra document.") is added to the manifest, with no `itemref`, and `content.xhtml` holds `<a href="extra.xhtml">Extra</a>`.

## History

- 2026-12-19: First version.
