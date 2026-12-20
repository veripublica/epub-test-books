# A DTBook content document in the spine

- Book: `dtbook-content-document.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.3/dtbook-content-document/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1035
- Issue: [#1035](https://github.com/veripublica/epub-test-books/issues/1035)
- Other clauses: OPF 2.0.1 `Section2.4`; OPS 2.0.1 `Section2.4.2`; ANSI/NISO Z39.86-2005 `TextIntro`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The EPUB 2 template's content.xhtml is replaced by content.xml, a DTBook document with the media type application/x-dtbook+xml. It has the dtbook-2005-2.dtd DOCTYPE, version="2005-2" and the DTBook namespace on dtbook, meta elements for dtb:uid (the package's identifier) and dc:Title in head, a doctitle in frontmatter, and one level1 with an h1 and a p in bodymatter. The manifest item, the spine and the NCX point to it. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. DTBook is one of the two OPS Preferred Vocabularies and an OPS Core Media Type, so the document needs no fallback and may stand in the spine. Z39.86-2005 section 4.1 names dtbook-2005-1.dtd, but OPS 2.0.1 Section 2.4.2 requires dtbook-2005-2.dtd, so the book uses 2005-2. The manifest does not list the DTD, as the EPUB 2 template reads OPF 2.0.1 Section 2.3, which contradicts itself on whether the listed DTDs need manifest items (books/templates/epub2-minimal/README.md, "Note on OPF Section2.3"). No book in the library uses DTBook, so a checker that rejects a DTBook spine item, or asks for a fallback, passes every existing book. The smilref attribute is left out, as OPS 2.0.1 Section 2.4.2.1 allows.

## Question

The EPUB 2 template's `content.xhtml` is replaced by `content.xml`, a DTBook document with the media type `application/x-dtbook+xml`. It has the `dtbook-2005-2.dtd` DOCTYPE, `version="2005-2"` and the DTBook namespace on `dtbook`, `meta` elements for `dtb:uid` (the package's identifier) and `dc:Title` in `head`, a `doctitle` in `frontmatter`, and one `level1` with an `h1` and a `p` in `bodymatter`. The manifest item, the spine and the NCX point to it. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section1.4.1.3`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.3):

> A document is a DTBook Content Document if and only if:
>
> 1. it is a well-formed XML document (as defined by XML 1.0); and
> 2. it is encoded in UTF-8 or UTF-16; and
> 3. it is a valid XML document, according to the DTBook DTD (http://www.daisy.org/z3986/2005/dtbook-2005-2.dtd); and
> 4. it has a MIME media type of application/x-dtbook+xml.

OPF 2.0.1, [`Section2.4`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4):

> An OPS Content Document must be of one of the following media types: application/xhtml+xml, application/x-dtbook+xml, the deprecated text/x-oeb1-document, and Out-Of-Line XML Island (with required fallback.)

OPS 2.0.1, [`Section2.4.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.4.2):

> DTBook, as described in Section 4 of the DAISY/NISO Standard, must be followed in DTBook OPS Publications. The content must validate against the dtbook-2005-2.dtd, which was the latest version at the time of this writing.

ANSI/NISO Z39.86-2005, [4.1 Introduction](https://daisy.org/z3986/2005/Z3986-2005.html#TextIntro):

> Two metadata items must be present in the `<head>` of compliant textual content files, contained in a `<meta>` element: dtb:uid and dc:Title.

## Expected result

Valid. DTBook is one of the two OPS Preferred Vocabularies and an OPS Core Media Type, so the document needs no fallback and may stand in the spine. Z39.86-2005 section 4.1 names `dtbook-2005-1.dtd`, but OPS 2.0.1 Section 2.4.2 requires `dtbook-2005-2.dtd`, so the book uses 2005-2. The manifest does not list the DTD, as the EPUB 2 template reads OPF 2.0.1 Section 2.3, which contradicts itself on whether the listed DTDs need manifest items (`books/templates/epub2-minimal/README.md`, "Note on OPF `Section2.3`"). No book in the library uses DTBook, so a checker that rejects a DTBook spine item, or asks for a fallback, passes every existing book. The `smilref` attribute is left out, as OPS 2.0.1 Section 2.4.2.1 allows.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i dtbook-content-document.epub -u --advisory` | no findings; VALID | `dtbook-content-document.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck dtbook-content-document.epub -u` | no findings; VALID | `dtbook-content-document.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template's `content.xhtml` is replaced by `content.xml`, a DTBook document (`application/x-dtbook+xml`), and the manifest item and the NCX point to it (`dtbook_doc()` and `dtbook_book()` in `scripts/lib/opsvariants.py`). It has the `dtbook-2005-2.dtd` DOCTYPE, `version="2005-2"` and the DTBook namespace on `dtbook`, `meta` elements for `dtb:uid` (the package's identifier) and `dc:Title` in `head`, a `doctitle` in `frontmatter`, and one `level1` with an `h1` and a `p` in `bodymatter`. The DTD is not in the manifest, as in the template.

## History

- 2026-12-19: First version.
