# A link with a fragment to a document that is not in the manifest

- Book: `link-fragment-not-in-manifest.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.3/link-fragment-not-in-manifest/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#746](https://github.com/veripublica/epub-test-books/issues/746)
- Other clauses: OPF 2.0.1 `Section1.4.1.2`, `Section2.4`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml links to extra.xhtml#extra. The file and the id exist, but the manifest does not list the file. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The book links to the document, so it is part of the publication, and the manifest must list it.

## Question

`content.xhtml` links to `extra.xhtml#extra`. The file and the `id` exist, but the manifest does not list the file. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.3`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3):

> The required manifest must provide a list of all the files that are part of the publication

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> the OPF Package Document includes one and only one manifest entry corresponding to each other file in the OPS Publication excluding the file or files that make up the OPF Package Document itself; and

OPF 2.0.1, [`Section2.4`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4):

> All OPS Content Documents that are part of the publication (i.e. are listed in the manifest) which are potentially reachable by any reference mechanism allowed in this specification must be included in the spine. Such reference mechanisms include, as a partial list, hypertext links within OPS Content Documents, and references by the NCX, Tours and Guide.

## Expected result

Invalid. The book links to the document, so it is part of the publication, and the manifest must list it.

The text can also be read the other way: section 2.4 calls a document part of the publication when it is listed in the manifest, and this one is not. This was asked in [w3c/epub-specs#3147](https://github.com/w3c/epub-specs/discussions/3147). The specification's editor [answered](https://github.com/w3c/epub-specs/discussions/3147#discussioncomment-20803057) that the link makes the document reachable, and that this "requires the linked document to be both in the manifest and spine". A collaborator of the repository [added](https://github.com/w3c/epub-specs/discussions/3147#discussioncomment-20803424) that "it was clearly meant to be non-conforming".

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i link-fragment-not-in-manifest.epub -u --advisory` | ERROR RSC-008, USAGE OPF-003; INVALID | `link-fragment-not-in-manifest.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-fragment-not-in-manifest.epub -u` | ERROR RSC-007, USAGE OPF-003; INVALID | `link-fragment-not-in-manifest.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report different messages but reach the same verdict.

epubveri reports RSC-008 (the file is not declared in the manifest), epubcheck RSC-007 (the file could not be found). The file is in the container, so RSC-008 fits better: [w3c/epubcheck#1794](https://github.com/w3c/epubcheck/issues/1794).

USAGE OPF-003 says the container holds a file that the manifest does not list. That is the same defect seen from the container, not a second one.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

`OEBPS/extra.xhtml` is put in the container with no manifest item and no spine entry. Its `div` has `id="extra"`. `content.xhtml` holds `<a href="extra.xhtml#extra">Extra</a>`.

## History

- 2026-12-03: First version.
- 2026-12-27: The Clause section also quotes OPF 2.0.1 section 2.4, and the expected result names the discussion in which its reading was confirmed (w3c/epub-specs#3147). The expected result is unchanged.
