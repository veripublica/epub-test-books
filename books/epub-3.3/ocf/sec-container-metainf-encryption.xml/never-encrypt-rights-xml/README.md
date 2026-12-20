# `encryption.xml` that declares `META-INF/rights.xml` encrypted

- Book: `never-encrypt-rights-xml.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container-metainf-encryption.xml/never-encrypt-rights-xml/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1009
- Issue: [#1009](https://github.com/veripublica/epub-test-books/issues/1009)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The container holds META-INF/rights.xml, an empty ext:rights root in its own namespace, as in the EPUB 2 set rights-xml-namespaced, and META-INF/encryption.xml declares it encrypted. The file's bytes are left as they are. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. META-INF/rights.xml is on the list of files that must not be encrypted. The file is present, so the CipherReference names an existing file (w3c/epub-specs#3106), and the declaration is the only defect. EPUB 3.3 sets no format for this file.

## Question

The container holds `META-INF/rights.xml`, an empty `ext:rights` root in its own namespace, as in the EPUB 2 set `rights-xml-namespaced`, and `META-INF/encryption.xml` declares it encrypted. The file's bytes are left as they are. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container-metainf-encryption.xml`](https://www.w3.org/TR/epub-33/#encryption-restrictions):

> EPUB creators MUST NOT encrypt the following files:
>
> - mimetype
> - META-INF/container.xml
> - META-INF/encryption.xml
> - META-INF/manifest.xml
> - META-INF/metadata.xml
> - META-INF/rights.xml
> - META-INF/signatures.xml
> - package document

## Expected result

Invalid. `META-INF/rights.xml` is on the list of files that must not be encrypted. The file is present, so the `CipherReference` names an existing file ([w3c/epub-specs#3106](https://github.com/w3c/epub-specs/issues/3106)), and the declaration is the only defect. EPUB 3.3 sets no format for this file.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i never-encrypt-rights-xml.epub -u --advisory` | ERROR SPEC-001; INVALID | `never-encrypt-rights-xml.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck never-encrypt-rights-xml.epub -u` | no findings; VALID | `never-encrypt-rights-xml.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** [w3c/epubcheck#1757](https://github.com/w3c/epubcheck/issues/1757), as for the other never-encrypt books.

SPEC-001 is epubveri's id for a specification rule that epubcheck has no id for. It is in epubveri's default output, not an `--advisory` finding, so it fails the book and sets the exit code. epubveri lists it under [Known differences from epubcheck](https://github.com/veripublica/epubveri/blob/main/AGENTS.md#known-differences-from-epubcheck).

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`META-INF/rights.xml` is added: an empty `ext:rights` root in its own namespace, as in the EPUB 2 set `rights-xml-namespaced`. `META-INF/encryption.xml` is added after `META-INF/container.xml`, written as for the AES sets (`_aes_xml()` in `scripts/lib/ocfvariants.py`): one `EncryptedKey` (`Id="EK"`) and one `EncryptedData` with `EncryptionMethod Algorithm="http://www.w3.org/2001/04/xmlenc#aes128-cbc"`, a `KeyInfo` that refers to `#EK`, and `CipherReference URI="META-INF/rights.xml"` (`never_encrypted_added()`).

## History

- 2026-12-19: First version.
