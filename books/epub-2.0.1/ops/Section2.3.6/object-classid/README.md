# An EPUB 2 `object` with `classid` and `codebase` (valid)

- Book: `object-classid.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.3.6/object-classid/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#881](https://github.com/veripublica/epub-test-books/issues/881)
- Other clauses: XHTML Modularization 1.1 `s_objectmodule`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an object has classid and codebase, and descriptive text as its fallback. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. XHTML 1.1 defines both attributes on object, and OPS 2.0.1 asks only for fallback information, which is there.

## Question

In `content.xhtml`, an `object` has `classid` and `codebase`, and descriptive text as its fallback. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section2.3.6`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.3.6):

> When adding objects whose data media type is not drawn from the OPS Core Media Type list or which reference an object implementation using the classid attribute, the object element must specify fallback information for the object, such as another object, an img element, or descriptive text.

XHTML Modularization 1.1, [`s_objectmodule`](https://www.w3.org/TR/xhtml-modularization/abstract_modules.html#s_objectmodule) (5.10. Object Module):

> The Object Module provides elements for general-purpose object inclusion.

> archive (URIs), classid (URI), codebase (URI), codetype (ContentType), data (URI), declare ("declare")

## Expected result

Valid. XHTML 1.1 defines both attributes on `object`, and OPS 2.0.1 asks only for fallback information, which is there.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i object-classid.epub -u --advisory` | no findings; VALID | `object-classid.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck object-classid.epub -u` | no findings; VALID | `object-classid.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds an `object` with the `classid` and the `codebase` of the example in OPS 2.0.1, and the text “A dull game.”

## History

- 2026-12-03: First version.
