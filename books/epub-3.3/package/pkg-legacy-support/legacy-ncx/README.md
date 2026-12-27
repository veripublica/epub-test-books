# An EPUB 3 package with a legacy NCX (valid)

- Book: `legacy-ncx.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/pkg-legacy-support/legacy-ncx/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1074
- Issue: [#1074](https://github.com/veripublica/epub-test-books/issues/1074)
- Other clauses: EPUB 3.3 `sec-spine-elem`; OPF 2.0.1 `Section2.4.2`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The EPUB 3 package has a legacy NCX: OEBPS/toc.ncx, the NCX of the EPUB 2 template with dtb:uid set to this book's unique identifier, a manifest item \<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>, and \<spine toc="ncx">. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Section 5.9 lets an EPUB creator include an NCX, the spine's toc attribute names it, and it conforms to its OPF 2.0.1 definition. The name of the uid meta needs a word: OPF 2.0.1 says dtb:id, while its own example and Z39.86-2005 section 8.4.1 use dtb:uid. The library's EPUB 2 template follows the example (ncx-no-uid notes the question), and this book does the same. The EPUB 2 tree tests the NCX in EPUB 2 packages; this book shows whether a checker accepts it in an EPUB 3 package. The section's note says checkers "should not alert EPUB creators about the presence of legacy features". The invalid counterpart, with a dtb:uid that differs from the unique identifier, is legacy-ncx-uid-mismatch.

## Question

The EPUB 3 package has a legacy NCX: `OEBPS/toc.ncx`, the NCX of the EPUB 2 template with `dtb:uid` set to this book's unique identifier, a manifest item `<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>`, and `<spine toc="ncx">`. Does a validator accept it?

## Clause

EPUB 3.3, [`pkg-legacy-support`](https://www.w3.org/TR/epub-33/#pkg-legacy-support):

> EPUB creators MAY include the legacy features defined in this section for compatibility purposes with EPUB 2 reading systems.

EPUB 3.3, [`sec-spine-elem`](https://www.w3.org/TR/epub-33/#sec-spine-elem):

> toc [optional] (legacy)

> The legacy toc attribute takes an IDREF [xml] that identifies the manifest item that represents the NCX.

OPF 2.0.1, [`Section2.4.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.2):

> the only required meta is that which contains a content reference to the OPF unique ID. For backwards compatibility reasons, the value of the name of that meta remains dtb:id.

## Expected result

Valid. Section 5.9 lets an EPUB creator include an NCX, the spine's `toc` attribute names it, and it conforms to its OPF 2.0.1 definition. The name of the uid meta needs a word: OPF 2.0.1 says `dtb:id`, while its own example and Z39.86-2005 section 8.4.1 use `dtb:uid`. The library's EPUB 2 template follows the example (`ncx-no-uid` notes the question), and this book does the same. The EPUB 2 tree tests the NCX in EPUB 2 packages; this book shows whether a checker accepts it in an EPUB 3 package. The section's note says checkers "should not alert EPUB creators about the presence of legacy features". The invalid counterpart, with a `dtb:uid` that differs from the unique identifier, is `legacy-ncx-uid-mismatch`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i legacy-ncx.epub -u --advisory` | USAGE OBS-001; VALID | `legacy-ncx.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck legacy-ncx.epub -u` | USAGE OBS-001; VALID | `legacy-ncx.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report USAGE OBS-001, "outdated", for the NCX. The note in section 5.9 says checkers "should not alert EPUB creators about the presence of legacy features"; the note is not normative, and a usage message does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/toc.ncx` is the EPUB 2 template's NCX for this book (its `dtb:uid` is this book's unique identifier, and it lists `about.xhtml` and `content.xhtml`), listed as `<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>`, and the spine is `<spine toc="ncx">` (`legacy_ncx()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-20: First version.
