# An EPUB 2 content document with an end tag that closes nothing, after a self-closed `div`

- Book: `stray-end-tag-after-self-closed-div.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/stray-end-tag-after-self-closed-div/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubsana and epubveri, for the shape from the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153); the markup as written in [veripublica/epubsana#10](https://github.com/veripublica/epubsana/issues/10)
- Issue: [#932](https://github.com/veripublica/epub-test-books/issues/932)
- Other clauses: XML 1.0 `GIMatch`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, the body holds \<div class="empty"/>\<div>\<p>Text\</p>\</div>\</div>. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The end tag \</div> comes while body is the open element. Its name does not match, which breaks the well-formedness constraint Element Type Match, so the document is not well-formed XML.

## Question

In `content.xhtml`, the body holds `<div class="empty"/><div><p>Text</p></div></div>`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a well-formed XML document (as defined by XML 1.0); and

XML 1.0, Fifth Edition, [`GIMatch`](https://www.w3.org/TR/xml/#GIMatch) (3 Logical Structures):

> The Name in an element's end-tag MUST match the element type in the start-tag.

## Expected result

Invalid. The end tag `</div>` comes while `body` is the open element. Its name does not match, which breaks the well-formedness constraint Element Type Match, so the document is not well-formed XML.

In XML, `<div class="empty"/>` is a complete element, so the last `</div>` closes nothing. An HTML parser reads the same bytes differently: on an element that is not void it behaves "as if the U+002F (/) is not present", so the first `div` stays open and the last `</div>` closes it. Deleting the end tag changes what an HTML parser builds.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i stray-end-tag-after-self-closed-div.epub -u --advisory` | FATAL RSC-016; INVALID | `stray-end-tag-after-self-closed-div.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck stray-end-tag-after-self-closed-div.epub -u` | FATAL RSC-016; INVALID | `stray-end-tag-after-self-closed-div.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` is the template's document with its body replaced by `<div class="empty"/><div><p>Text</p></div></div>`.

## History

- 2026-12-09: First version.
- 2026-12-09: The header links where the markup is written down, epubsana#10 (epubsana's review).
