# A manifest `href` that writes the `#` of a file name as `%23` (valid)

- Book: `item-href-number-sign-encoded.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.3/item-href-number-sign-encoded/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#736](https://github.com/veripublica/epub-test-books/issues/736)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The container holds OEBPS/extra#1.xhtml, and its manifest item has href="extra%231.xhtml". Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. %23 is a # that does not start a fragment, so the href names the file. # is not among the characters a file name may not have. This is the valid twin of item-href-number-sign.

## Question

The container holds `OEBPS/extra#1.xhtml`, and its manifest item has `href="extra%231.xhtml"`. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.3`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3):

> The URIs in href attributes of item elements in the manifest must not use fragment identifiers.

## Expected result

Valid. `%23` is a `#` that does not start a fragment, so the `href` names the file. `#` is not among the characters a file name may not have. This is the valid twin of `item-href-number-sign`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i item-href-number-sign-encoded.epub -u --advisory` | no findings; VALID | `item-href-number-sign-encoded.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck item-href-number-sign-encoded.epub -u` | no findings; VALID | `item-href-number-sign-encoded.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/extra#1.xhtml` is added to the container, to the manifest as `href="extra%231.xhtml"`, and to the spine.

## History

- 2026-12-03: First version.
