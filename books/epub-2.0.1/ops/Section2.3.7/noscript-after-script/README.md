# A `noscript` after its `script`

- Book: `noscript-after-script.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.3.7/noscript-after-script/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1042
- Issue: [#1042](https://github.com/veripublica/epub-test-books/issues/1042)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml holds \<script type="text/javascript">var a = 1;\</script> and then \<noscript>\<p>No script.\</p>\</noscript>: noscript-before-script with the two elements in the other order. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The noscript comes after the closing tag of its script, and its content is a block element, as XHTML 1.1 asks. This is the valid twin of noscript-before-script; no other EPUB 2 set has a noscript.

## Question

`content.xhtml` holds `<script type="text/javascript">var a = 1;</script>` and then `<noscript><p>No script.</p></noscript>`: `noscript-before-script` with the two elements in the other order. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section2.3.7`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.3.7):

> If noscript is included, whose purpose is to display some message if the Reading System chooses not to execute the script, it must appear after the closing tag of the script it is associated with.

## Expected result

Valid. The `noscript` comes after the closing tag of its `script`, and its content is a block element, as XHTML 1.1 asks. This is the valid twin of `noscript-before-script`; no other EPUB 2 set has a `noscript`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i noscript-after-script.epub -u --advisory` | no findings; VALID | `noscript-after-script.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck noscript-after-script.epub -u` | no findings; VALID | `noscript-after-script.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<script type="text/javascript">var a = 1;</script>` and then `<noscript><p>No script.</p></noscript>`: `noscript-before-script` with the two elements in the other order.

## History

- 2026-12-19: First version.
