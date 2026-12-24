# An `ops:switch` nested in an `ops:default`

- Book: `switch-nested.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.6.3.1.1/switch-nested/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after a user report on MobileRead (thread 374286)
- Issue: [#634](https://github.com/veripublica/epub-test-books/issues/634)
- Other clauses: OPS 2.0.1 `Section2.1`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has an ops:switch whose default holds a second ops:switch. The inner default holds a p. content.xhtml has no DOCTYPE, since OPS 2.0.1 does not allow a document with inline SVG or an XML island to reference the XHTML DTD. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The schema lets a default hold switches. With both switches replaced by the content of their defaults, the div holds a p.

## Question

In `content.xhtml`, the `ops:default` of an `ops:switch` holds a second `ops:switch`, whose own `ops:default` holds a `p`. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section2.6.3.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.6.3.1):

> The normative definition of the switch element and its contained elements can be found in the OPS Schema.

OPS 2.0.1, [Appendix B: The OPS Schema](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#AppendixB), the definition of `switch` (whitespace added):

```xml
<element name="switch">
  <optional><attribute name="id"><data type="ID"/></attribute></optional>
  <oneOrMore>
    <element name="case">
      <optional><attribute name="id"><data type="ID"/></attribute></optional>
      <attribute name="required-namespace"><text/></attribute>
      <optional><attribute name="required-modules"><text/></attribute></optional>
      <zeroOrMore><ref name="OPS.switch"/></zeroOrMore>
    </element>
  </oneOrMore>
  <element name="default">
      <optional><attribute name="id"><data type="ID"/></attribute></optional>
      <zeroOrMore><ref name="OPS.switch"/></zeroOrMore>
  </element>
</element>
```

OPS 2.0.1, [`Section2.6.3.1.3`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.6.3.1.3):

> The default element must contain only XML nodes that would be allowed at the point of the document where its parent switch element was used. More precisely, a document is considered valid if and only if replacing all switch elements with the content of their child default elements yields a valid document.

content.xhtml has no DOCTYPE because of OPS 2.0.1, [`Section2.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.1):

> As with any DTD referenced from the DOCTYPE declaration, OPS XHTML Content Documents must not reference the XHTML DTD unless such documents are valid with respect to that DTD (i.e. it does not include Inline XML Islands or inline SVG).

## Expected result

Valid. The schema lets a default hold switches. With both switches replaced by the content of their defaults, the `div` holds a `p`.

The document has no DOCTYPE. Section 2.1 forbids the XHTML DTD in a document with inline SVG or an XML island, and sections 2.5 and 2.6 allow both in a valid document, so for this document leaving the DOCTYPE out is the form OPS 2.0.1 asks for. Whether a document with neither may leave it out is still open in #27.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i switch-nested.epub -u --advisory` | no findings; VALID | `switch-nested.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck switch-nested.epub -u` | no findings; VALID | `switch-nested.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds, in the template's `div`:

```xml
<ops:switch xmlns:ops="http://www.idpf.org/2007/ops"><ops:case required-namespace="http://www.w3.org/1998/Math/MathML"><math xmlns="http://www.w3.org/1998/Math/MathML"><mi>x</mi></math></ops:case><ops:default><ops:switch xmlns:ops="http://www.idpf.org/2007/ops"><ops:case required-namespace="http://www.w3.org/1998/Math/MathML"><math xmlns="http://www.w3.org/1998/Math/MathML"><mi>x</mi></math></ops:case><ops:default><p>x</p></ops:default></ops:switch></ops:default></ops:switch>
```

`content.xhtml` has no DOCTYPE (`without_doctype()` in `scripts/lib/opsvariants.py`): OPS 2.0.1 §2.1 forbids the XHTML DTD in a document with inline SVG or an XML island.

## History

- 2026-11-18: First version.
- 2026-12-19: The XHTML 1.1 DOCTYPE is taken out of `content.xhtml`. With it, the book was invalid as built under OPS 2.0.1 §2.1, and both verifiers missed that (#973). The expected result, valid, is unchanged.
