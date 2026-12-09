# A manifest `href` with a `#` that belongs to the file name

- Book: `item-href-number-sign.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.3/item-href-number-sign/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#735](https://github.com/veripublica/epub-test-books/issues/735)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The container holds OEBPS/extra#1.xhtml, and its manifest item has href="extra#1.xhtml". Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. In a URL, # starts the fragment, so this href names the file extra with the fragment 1.xhtml. A manifest href may not have a fragment, and there is no file extra.

## Question

The container holds `OEBPS/extra#1.xhtml`, and its manifest item has `href="extra#1.xhtml"`. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.3`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3):

> The URIs in href attributes of item elements in the manifest must not use fragment identifiers.

## Expected result

Invalid. In a URL, `#` starts the fragment, so this `href` names the file `extra` with the fragment `1.xhtml`. A manifest `href` may not have a fragment, and there is no file `extra`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i item-href-number-sign.epub -u --advisory` | ERROR RSC-001, USAGE OPF-003; INVALID | `item-href-number-sign.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck item-href-number-sign.epub -u` | ERROR RSC-001, USAGE OPF-003; INVALID | `item-href-number-sign.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

USAGE OPF-003 says the container holds a file that the manifest does not list. That is the same defect seen from the container, not a second one.

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

`OEBPS/extra#1.xhtml` is added to the container, to the manifest as `href="extra#1.xhtml"`, and to the spine.

## History

- 2026-12-03: First version.
