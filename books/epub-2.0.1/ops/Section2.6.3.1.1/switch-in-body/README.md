# An `ops:switch` directly in `body`

- Book: `switch-in-body.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.6.3.1.1/switch-in-body/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after a user report on MobileRead (thread 374286)
- Issue: [#632](https://github.com/veripublica/epub-test-books/issues/632)
- Other clauses: OPS 2.0.1 `Section2.1`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has an ops:switch directly in body, after the template's div. The switch has an id, a case holding MathML, and a default holding a p. content.xhtml has no DOCTYPE, since OPS 2.0.1 does not allow a document with inline SVG or an XML island to reference the XHTML DTD. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The switch has one case and then one default. With the switch replaced by the content of its default, body holds a p, which XHTML 1.1 allows.

## Question

In `content.xhtml`, an `ops:switch` with an `id` stands directly in `body`. It holds a MathML `ops:case` and an `ops:default` with a `p`. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section2.6.3.1.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.6.3.1.1):

> It contains zero or more case elements, and must contain one default element.

OPS 2.0.1, [`Section2.6.3.1.3`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.6.3.1.3):

> The default element must contain only XML nodes that would be allowed at the point of the document where its parent switch element was used. More precisely, a document is considered valid if and only if replacing all switch elements with the content of their child default elements yields a valid document.

content.xhtml has no DOCTYPE because of OPS 2.0.1, [`Section2.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.1):

> As with any DTD referenced from the DOCTYPE declaration, OPS XHTML Content Documents must not reference the XHTML DTD unless such documents are valid with respect to that DTD (i.e. it does not include Inline XML Islands or inline SVG).

## Expected result

Valid. The switch has one case and then one default. With the switch replaced by the content of its default, `body` holds a `p`, which XHTML 1.1 allows.

The document has no DOCTYPE. Section 2.1 forbids the XHTML DTD in a document with inline SVG or an XML island, and sections 2.5 and 2.6 allow both in a valid document, so for this document leaving the DOCTYPE out is the form OPS 2.0.1 asks for. Whether a document with neither may leave it out is still open in #27.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i switch-in-body.epub -u --advisory` | no findings; VALID | `switch-in-body.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck switch-in-body.epub -u` | no findings; VALID | `switch-in-body.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds, directly in `body`, after the template's `div`:

```xml
<ops:switch xmlns:ops="http://www.idpf.org/2007/ops" id="island"><ops:case required-namespace="http://www.w3.org/1998/Math/MathML"><math xmlns="http://www.w3.org/1998/Math/MathML"><mi>x</mi></math></ops:case><ops:default><p>x</p></ops:default></ops:switch>
```

`content.xhtml` has no DOCTYPE (`without_doctype()` in `scripts/lib/opsvariants.py`): OPS 2.0.1 §2.1 forbids the XHTML DTD in a document with inline SVG or an XML island.

## History

- 2026-11-18: First version.
- 2026-12-19: The XHTML 1.1 DOCTYPE is taken out of `content.xhtml`. With it, the book was invalid as built under OPS 2.0.1 §2.1, and both verifiers missed that (#973). The expected result, valid, is unchanged.
