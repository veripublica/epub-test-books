# A content document encrypted with AES-128-CBC, with no `EncryptedKey` (valid)

- Book: `aes-no-encrypted-key.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.4/ocf/sec-encryption.xml-encryption/aes-no-encrypted-key/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, after w3c/epub-specs#3112 and #3130
- Issue: [#721](https://github.com/veripublica/epub-test-books/issues/721)
- Other clauses: EPUB 3.3 `elemdef-encryption` (the twin set `epub-3.3/ocf/sec-encryption.xml-encryption/aes-no-encrypted-key`)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

OEBPS/content.xhtml is encrypted with AES-128-CBC, and META-INF/encryption.xml describes it with one EncryptedData that names its key (KeyName epub-test-books) and no EncryptedKey. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid under EPUB 3.4, whose encryption element takes zero or more EncryptedKey elements (w3c/epub-specs#3112). Under EPUB 3.3 the same book is invalid; that is a separate set.

## Question

`OEBPS/content.xhtml` is encrypted, and `META-INF/encryption.xml` has an `EncryptedData` for it but no `EncryptedKey`. Does a validator accept the book?

## Clause

EPUB 3.4, [`elemdef-encryption`](https://www.w3.org/TR/epub-34/#elemdef-encryption) (4.2.6.3.2.1 The encryption element; Candidate Recommendation Draft, 25 November 2026):

> EncryptedKey [0 or more]

> Each EncryptedKey element describes an encryption key used in the container, while each EncryptedData element describes an encrypted file.

> When the CipherData element occurs as the child of EncryptedData, it MUST have a child CipherReference element whose URI attribute references a container resource.

## Expected result

Valid. EPUB 3.4 lets `encryption` hold no `EncryptedKey` at all, and it no longer says that each `EncryptedData` refers to one ([w3c/epub-specs#3112](https://github.com/w3c/epub-specs/issues/3112), [#3114](https://github.com/w3c/epub-specs/pull/3114)). As that pull request notes, XML Encryption lets `KeyInfo` name a key held elsewhere; this book's `KeyName` names one. The `CipherData` has a `CipherReference` to `OEBPS/content.xhtml`, which is in the container.

EPUB 3.3 asks for "EncryptedKey [1 or more]", and the Working Group answered that the change applies to EPUB 3.4 only ([w3c/epub-specs#3130](https://github.com/w3c/epub-specs/issues/3130)). So the same book under EPUB 3.3 is the invalid twin set `epub-3.3/ocf/sec-encryption.xml-encryption/aes-no-encrypted-key`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i aes-no-encrypted-key.epub -u --advisory` | INFO RSC-004; VALID | `aes-no-encrypted-key.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck aes-no-encrypted-key.epub -u` | INFO RSC-004; VALID | `aes-no-encrypted-key.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

INFO RSC-004 says the encrypted document is not checked. That does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

As the EPUB 3.3 twin: `OEBPS/content.xhtml` is replaced by its AES-128-CBC encryption, as in `aes-encrypted-content` (`scripts/lib/miniaes.py`; fixed key and IV in `scripts/lib/ocfvariants.py`). `META-INF/encryption.xml` is added after `META-INF/container.xml`. It has one `EncryptedData` with `EncryptionMethod Algorithm="http://www.w3.org/2001/04/xmlenc#aes128-cbc"`, `KeyInfo` holding `KeyName` `epub-test-books`, and `CipherReference URI="OEBPS/content.xhtml"`, and no `EncryptedKey`. The entry is stored, not Deflate-compressed.

## History

- 2026-11-30: First version.
