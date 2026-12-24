# `encryption.xml` that declares `META-INF/metadata.xml` encrypted

- Book: `encryption-declares-metadata-xml.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ocf/Section3.5.5/encryption-declares-metadata-xml/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1029
- Issue: [#1029](https://github.com/veripublica/epub-test-books/issues/1029)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

META-INF/encryption.xml declares META-INF/metadata.xml encrypted with AES-128-CBC, the file of metadata-xml-namespaced. The file's bytes are left as they are. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. META-INF/metadata.xml is on the list of files that must never be encrypted. The file is present, so the declaration names an existing file, and it is the only defect.

## Question

`META-INF/encryption.xml` declares `META-INF/metadata.xml` encrypted with AES-128-CBC, the file of `metadata-xml-namespaced`. The file's bytes are left as they are. Does a validator reject the book?

## Clause

OCF 2.0.1, [section 3.5.5](https://idpf.org/epub/20/spec/OCF_2.0.1_draft.doc) (Encryption – META-INF/encryption.xml (Optional); Recommended Specification, 4 September 2010):

> The following files MUST never be encrypted (regardless of whether default or specific encryption is requested):

> mimetype

> META-INF/container.xml

> META-INF/manifest.xml

> META-INF/metadata.xml

> META-INF/signatures.xml

> META-INF/encryption.xml

> META-INF/rights.xml

> EPUB rootfile (the OPF Package file)

## Expected result

Invalid. `META-INF/metadata.xml` is on the list of files that must never be encrypted. The file is present, so the declaration names an existing file, and it is the only defect.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i encryption-declares-metadata-xml.epub -u --advisory` | ERROR SPEC-001; INVALID | `encryption-declares-metadata-xml.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck encryption-declares-metadata-xml.epub -u` | no findings; VALID | `encryption-declares-metadata-xml.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** [w3c/epubcheck#1757](https://github.com/w3c/epubcheck/issues/1757), opened for EPUB 3; the same happens at EPUB 2.

SPEC-001 is epubveri's id for a specification rule that epubcheck has no id for. It is in epubveri's default output, not an `--advisory` finding, so it fails the book and sets the exit code.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`META-INF/metadata.xml` is added: the file of `metadata-xml-namespaced`. `META-INF/encryption.xml` is added after `META-INF/container.xml`: one `EncryptedKey` (`Id="EK"`) and one `EncryptedData` with `EncryptionMethod Algorithm="http://www.w3.org/2001/04/xmlenc#aes128-cbc"`, a `KeyInfo` that refers to `#EK`, and `CipherReference URI="META-INF/metadata.xml"` (`never_encrypted()` in `scripts/lib/ocf2variants.py`).

## History

- 2026-12-19: First version.
