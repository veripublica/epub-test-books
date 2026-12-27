# An EPUB 2 document with an XHTML 1.0 DOCTYPE whose DTD the manifest does not list

- Book: `doctype-xhtml10-dtd-not-in-manifest.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.3/doctype-xhtml10-dtd-not-in-manifest/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, which asked whether an EPUB 2 document may name XHTML 1.0 at all
- Issue: [#1133](https://github.com/veripublica/epub-test-books/issues/1133)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The DOCTYPE of content.xhtml names the XHTML 1.0 Strict DTD, and the manifest does not list that DTD. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The manifest must list a DTD that a document references, and XHTML 1.0 is not among the exceptions.

## Question

The DOCTYPE of `content.xhtml` names the XHTML 1.0 Strict DTD, and the manifest does not list that DTD. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.3`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.3):

> All DTDs and external entities (including, but not limited to, external DTD references) referenced by XML documents listed in the package manifest are considered part of the publication and thus must also be listed in the manifest. As an exception to that rule, DTDs of certain core document types do not need to be included.

> XHTML 1.1 DTD (www.w3.org/TR/xhtml11/DTD/xhtml11.dtd)

## Expected result

Invalid. The manifest must list a DTD that a document references, and XHTML 1.0 is not among the exceptions.

The exceptions are the DTDs of SVG 1.1, XHTML 1.1, DTBook and the NCX. The specification introduces them as "The list of DTDs that do need to be included in the manifest"; a "not" is missing there, since the list follows "As an exception to that rule". `entity-nbsp` (valid) has the XHTML 1.1 DOCTYPE and does not list its DTD.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i doctype-xhtml10-dtd-not-in-manifest.epub -u --advisory` | ERROR HTM-004; INVALID | `doctype-xhtml10-dtd-not-in-manifest.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck doctype-xhtml10-dtd-not-in-manifest.epub -u` | ERROR HTM-004; INVALID | `doctype-xhtml10-dtd-not-in-manifest.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report the DOCTYPE itself (HTM-004), not the missing manifest item.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template with one change. The DOCTYPE of `content.xhtml` is `<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">`.

## History

- 2026-12-27: First version.
