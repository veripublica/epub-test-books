# A legacy NCX in an EPUB 3 package whose `dtb:uid` differs from the unique identifier

- Book: `legacy-ncx-uid-mismatch.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-item-elem/legacy-ncx-uid-mismatch/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1077
- Issue: [#1077](https://github.com/veripublica/epub-test-books/issues/1077)
- Other clauses: EPUB 3.3 `sec-core-media-types`; OPF 2.0.1 `Section2.4.2`; EPUB 3.4 `sec-obs-conform`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The EPUB 3 package has a legacy NCX, as in legacy-ncx, but the NCX's dtb:uid differs from the package's unique identifier, as in the EPUB 2 set ncx-uid-mismatch. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The NCX's media type points to OPF 2.0.1 as its specification, and OPF 2.0.1 requires the meta carrying the unique identifier. Here it carries another value. The same OPF paragraph says the name of that meta "remains dtb:id", while its own example, Z39.86-2005 section 8.4.1 and the EPUB 2 template use dtb:uid; the book is invalid on either name, since no meta in the NCX carries the unique identifier; ncx-no-uid reasons the same way for its book. The EPUB 2 set ncx-uid-mismatch is invalid for the same reason. EPUB 3.3's note in section 5.9.2 reads the legacy features the same way ("EPUB conformance checkers must alert EPUB creators if a legacy feature does not conform to its definition"), and EPUB 3.4 states it as a requirement. The valid counterpart is legacy-ncx, an EPUB 3 package with a legacy NCX.

## Question

The EPUB 3 package has a legacy NCX, as in `legacy-ncx`, but the NCX's `dtb:uid` differs from the package's unique identifier, as in the EPUB 2 set `ncx-uid-mismatch`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-item-elem`](https://www.w3.org/TR/epub-33/#sec-item-elem):

> The publication resource identified by an item element MUST conform to the applicable specification(s) as inferred from the MIME media type [rfc2046] provided in the media-type attribute.

EPUB 3.3, [`sec-core-media-types`](https://www.w3.org/TR/epub-33/#sec-core-media-types):

> | application/x-dtbncx+xml | [opf-201] | The legacy NCX. |

OPF 2.0.1, [`Section2.4.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.2):

> the only required meta is that which contains a content reference to the OPF unique ID.

EPUB 3.4, [`sec-obs-conform`](https://www.w3.org/TR/epub-34/#sec-obs-conform) (E.1 Outdated features; Candidate Recommendation Draft, 18 December 2026):

> EPUB publications MAY include outdated features defined in this section, but their usage MUST conform to their referenced definitions.

## Expected result

Invalid. The NCX's media type points to OPF 2.0.1 as its specification, and OPF 2.0.1 requires the meta carrying the unique identifier. Here it carries another value. The same OPF paragraph says the name of that meta "remains dtb:id", while its own example, Z39.86-2005 section 8.4.1 and the EPUB 2 template use `dtb:uid`; the book is invalid on either name, since no meta in the NCX carries the unique identifier; `ncx-no-uid` reasons the same way for its book. The EPUB 2 set `ncx-uid-mismatch` is invalid for the same reason. EPUB 3.3's note in section 5.9.2 reads the legacy features the same way ("EPUB conformance checkers must alert EPUB creators if a legacy feature does not conform to its definition"), and EPUB 3.4 states it as a requirement. The valid counterpart is `legacy-ncx`, an EPUB 3 package with a legacy NCX.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i legacy-ncx-uid-mismatch.epub -u --advisory` | ERROR NCX-001, USAGE OBS-001; INVALID | `legacy-ncx-uid-mismatch.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck legacy-ncx-uid-mismatch.epub -u` | USAGE OBS-001, ERROR NCX-001; INVALID | `legacy-ncx-uid-mismatch.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages: NCX-001 for the `dtb:uid`, and USAGE OBS-001 for the NCX itself, as in `legacy-ncx`.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`legacy-ncx` with the NCX's `dtb:uid` set to `urn:uuid:00000000-0000-5000-8000-000000000000`, as in `ncx-uid-mismatch` (`legacy_ncx()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-20: First version.
