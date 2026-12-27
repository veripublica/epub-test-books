# A configuration file in `META-INF` that is not a reserved file (valid)

- Book: `metainf-config-file.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-metainf-inc/metainf-config-file/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1068
- Issue: [#1068](https://github.com/veripublica/epub-test-books/issues/1068)
- Other clauses: EPUB Reading Systems 3.3 `sec-container-metainf-inc`; EPUB 3.3 `sec-container-file-and-dir-structure`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The container also holds META-INF/options.xml, a small well-formed XML file, \<options xmlns="https://example.org/epub-test-books/ns"/>. It is not in the manifest and nothing refers to it. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid, on the reading that "specifically" names the files the specification defines and does not exclude others. No sentence puts a MUST on EPUB creators against another configuration file in META-INF, and the Reading Systems sentence presumes such files occur. The file is not in the manifest, and nothing in the publication refers to it, as the last two sentences require. The sentence on "all other files" keeps files other than configuration files out of META-INF; options.xml is a configuration file, a file for reading systems that the publication does not use. The sentence comes from [w3c/epub-specs#1205](https://github.com/w3c/epub-specs/issues/1205), which replaced "Files other than the ones listed in that section MAY be included in the META-INF directory" with the present wording. In that thread a participant gave a licence file and a reading-system vendor's fixed-layout metadata file, neither in the manifest, as files that "would be okay as 'configuration' files in META-INF", so the list was meant to be open.

## Question

The container also holds `META-INF/options.xml`, a small well-formed XML file, `<options xmlns="https://example.org/epub-test-books/ns"/>`. It is not in the manifest and nothing refers to it. Every other file is the EPUB 3 template. Does a validator accept the book?

## Clause

EPUB 3.3, [`sec-container-metainf-inc`](https://www.w3.org/TR/epub-33/#sec-container-metainf-inc):

> This directory is reserved for configuration files, specifically those defined in 4.2.6.3 Reserved files.

EPUB Reading Systems 3.3, [`sec-container-metainf-inc`](https://www.w3.org/TR/epub-rs-33/#sec-container-metainf-inc):

> Reading systems MUST NOT fail when encountering configuration files in the META-INF directory not listed in Reserved files [epub-33].

EPUB 3.3, [`sec-container-file-and-dir-structure`](https://www.w3.org/TR/epub-33/#sec-container-file-and-dir-structure):

> Files in the META-INF directory and the mimetype file are not publication resources so MUST NOT be listed in the manifest.

> EPUB creators MAY locate all other files within the OCF abstract container in any location descendant from the root directory, provided they are not within the META-INF directory. EPUB creators MUST NOT reference files in the META-INF directory from an EPUB publication.

## Expected result

Valid, on the reading that "specifically" names the files the specification defines and does not exclude others. No sentence puts a MUST on EPUB creators against another configuration file in `META-INF`, and the Reading Systems sentence presumes such files occur. The file is not in the manifest, and nothing in the publication refers to it, as the last two sentences require. The sentence on "all other files" keeps files other than configuration files out of `META-INF`; `options.xml` is a configuration file, a file for reading systems that the publication does not use. The sentence comes from [w3c/epub-specs#1205](https://github.com/w3c/epub-specs/issues/1205), which replaced "Files other than the ones listed in that section MAY be included in the META-INF directory" with the present wording. In that thread a participant gave a licence file and a reading-system vendor's fixed-layout metadata file, neither in the manifest, as files that "would be okay as 'configuration' files in META-INF", so the list was meant to be open.

The other reading takes "reserved for configuration files, specifically those defined in 4.2.6.3" as limiting the directory to the reserved files. Then `options.xml` is one of the "other files" that may not be within `META-INF`, and the book is invalid; the Reading Systems sentence would then be error recovery.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i metainf-config-file.epub -u --advisory` | no findings; VALID | `metainf-config-file.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck metainf-config-file.epub -u` | no findings; VALID | `metainf-config-file.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with `META-INF/options.xml` added to the container: `<?xml version="1.0" encoding="UTF-8"?>`, then `<options xmlns="https://example.org/epub-test-books/ns"/>` (`metainf_config_file()` in `scripts/lib/ocfvariants.py`).

## History

- 2026-12-20: First version.
