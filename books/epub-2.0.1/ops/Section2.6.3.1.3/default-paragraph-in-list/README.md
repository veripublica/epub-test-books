# An `ops:switch` in a `ul`, with a `p` in its default

- Book: `default-paragraph-in-list.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.6.3.1.3/default-paragraph-in-list/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after a user report on MobileRead (thread 374286)
- Issue: [#645](https://github.com/veripublica/epub-test-books/issues/645)
- Other clauses: OPS 2.0.1 `Section2.1`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has a ul with an li and an ops:switch. The switch's default holds a p. content.xhtml has no DOCTYPE, since OPS 2.0.1 does not allow a document with inline SVG or an XML island to reference the XHTML DTD. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. With the switch replaced by the content of its default, the ul holds a p, and XHTML 1.1 allows only li there.

## Question

In `content.xhtml`, a `ul` holds an `li` and an `ops:switch` whose `ops:default` holds a `p`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section2.6.3.1.3`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.6.3.1.3):

> The default element must contain only XML nodes that would be allowed at the point of the document where its parent switch element was used. More precisely, a document is considered valid if and only if replacing all switch elements with the content of their child default elements yields a valid document.

content.xhtml has no DOCTYPE because of OPS 2.0.1, [`Section2.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.1):

> As with any DTD referenced from the DOCTYPE declaration, OPS XHTML Content Documents must not reference the XHTML DTD unless such documents are valid with respect to that DTD (i.e. it does not include Inline XML Islands or inline SVG).

## Expected result

Invalid. With the switch replaced by the content of its default, the `ul` holds a `p`, and XHTML 1.1 allows only `li` there.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i default-paragraph-in-list.epub -u --advisory` | ERROR RSC-005; INVALID | `default-paragraph-in-list.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck default-paragraph-in-list.epub -u` | ERROR RSC-005; INVALID | `default-paragraph-in-list.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds, in the template's `div`:

```xml
<ul><li>a</li><ops:switch xmlns:ops="http://www.idpf.org/2007/ops"><ops:case required-namespace="http://www.w3.org/1998/Math/MathML"><math xmlns="http://www.w3.org/1998/Math/MathML"><mi>x</mi></math></ops:case><ops:default><p>b</p></ops:default></ops:switch></ul>
```

`content.xhtml` has no DOCTYPE (`without_doctype()` in `scripts/lib/opsvariants.py`): OPS 2.0.1 §2.1 forbids the XHTML DTD in a document with inline SVG or an XML island.

## History

- 2026-11-18: First version.
- 2026-12-19: The XHTML 1.1 DOCTYPE is taken out of `content.xhtml`. With it, the book showed a second defect under OPS 2.0.1 §2.1 next to the one it was built for (#973). The expected result is unchanged.
