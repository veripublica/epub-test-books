# A stylesheet named `style.opf`

- Book: `stylesheet-opf-extension.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.4.1.2/stylesheet-opf-extension/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #994
- Issue: [#994](https://github.com/veripublica/epub-test-books/issues/994)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The stylesheet is OEBPS/style.opf, listed in the manifest as text/css and linked from content.xhtml. It holds p { margin: 0; }. Does a validator reject a second file with the extension .opf in the publication? Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. style.opf is in the manifest, so it is a file in the Publication, and it is not the root file. Only the extension is wrong: the file is a valid CSS2 style sheet and its manifest entry gives its media type. In rootfile-two-opf (valid) the second .opf is a separate rendition named in container.xml and is not in the first package's manifest, so this clause does not reach it.

## Question

The stylesheet is `OEBPS/style.opf`, listed in the manifest as `text/css` and linked from `content.xhtml`. It holds `p { margin: 0; }`. Does a validator reject a second file with the extension `.opf` in the publication?

## Clause

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> only one file in the Publication may use the file extension .opf. If such a file is present, it must be the "root file" of the OPF Package Document; and

## Expected result

Invalid. `style.opf` is in the manifest, so it is a file in the Publication, and it is not the root file. Only the extension is wrong: the file is a valid CSS2 style sheet and its manifest entry gives its media type. In `rootfile-two-opf` (valid) the second `.opf` is a separate rendition named in `container.xml` and is not in the first package's manifest, so this clause does not reach it.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i stylesheet-opf-extension.epub -u --advisory` | ERROR SPEC-014; INVALID | `stylesheet-opf-extension.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck stylesheet-opf-extension.epub -u` | no findings; VALID | `stylesheet-opf-extension.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: SPEC-014 is a manifest item other than the package document with the `.opf` extension. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.59.0 gave no finding here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

`OEBPS/style.opf` holds `p { margin: 0; }`. It is listed in the manifest as `text/css`, and `content.xhtml` links to it with `<link rel="stylesheet" type="text/css" href="style.opf"/>`.

## History

- 2026-12-19: First version.
