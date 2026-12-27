# A configuration file in `META-INF` that OCF does not name (valid)

- Book: `metainf-config-file.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ocf/Section3.5/metainf-config-file/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1067
- Issue: [#1067](https://github.com/veripublica/epub-test-books/issues/1067)
- Other clauses: OCF 2.0.1 section 3.1

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The container also holds META-INF/options.xml, a small well-formed XML file: \<?xml version="1.0" encoding="UTF-8"?>, then \<options xmlns="https://example.org/epub-test-books/ns"/>. The conformance section of OCF 2.0.1 asks every XML file in the container for an XML declaration, as in rights-xml-unqualified. It is not in the manifest and nothing refers to it. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. OCF 2.0.1 expects files at the META-INF/ level other than the ones it names, and tells reading systems to ignore them. No sentence forbids a container to hold one. Section 3.1 keeps files used by the publication rendition out of META-INF, and options.xml is not used by it: it is not in the manifest and nothing links to it. extra-file-in-root and extra-unlisted-file show the same for a stray file outside META-INF.

## Question

The container also holds `META-INF/options.xml`, a small well-formed XML file: `<?xml version="1.0" encoding="UTF-8"?>`, then `<options xmlns="https://example.org/epub-test-books/ns"/>`. The conformance section of OCF 2.0.1 asks every XML file in the container for an XML declaration, as in `rights-xml-unqualified`. It is not in the manifest and nothing refers to it. Every other file is the EPUB 2 template. Does a validator accept the book?

## Clause

OCF 2.0.1, [section 3.5](https://idpf.org/epub/20/spec/OCF_2.0.1_draft.doc) (META-INF; Recommended Specification, 4 September 2010):

> The semantics of the following files that MAY be present at the “META-INF/” level are specified.  All other files found at the “META-INF/” level MUST be ignored by conformant OCF Reading Systems.

OCF 2.0.1, [section 3.1](https://idpf.org/epub/20/spec/OCF_2.0.1_draft.doc) (File and Directory Structure; Recommended Specification, 4 September 2010):

> All other files used by the publication rendition(s) within the Abstract Container MAY be in any location descendant from the root directory except for “mimetype” at the root level or within the META-INF directory.

## Expected result

Valid. OCF 2.0.1 expects files at the `META-INF/` level other than the ones it names, and tells reading systems to ignore them. No sentence forbids a container to hold one. Section 3.1 keeps files used by the publication rendition out of `META-INF`, and `options.xml` is not used by it: it is not in the manifest and nothing links to it. `extra-file-in-root` and `extra-unlisted-file` show the same for a stray file outside `META-INF`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i metainf-config-file.epub -u --advisory` | no findings; VALID | `metainf-config-file.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck metainf-config-file.epub -u` | no findings; VALID | `metainf-config-file.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template, with `META-INF/options.xml` added to the container: `<?xml version="1.0" encoding="UTF-8"?>`, then `<options xmlns="https://example.org/epub-test-books/ns"/>` (`metainf_config_file()` in `scripts/lib/ocf2variants.py`).

## History

- 2026-12-20: First version.
