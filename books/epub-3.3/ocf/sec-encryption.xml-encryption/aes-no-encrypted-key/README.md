# A content document encrypted with AES-128-CBC, with no `EncryptedKey` (invalid)

- Book: `aes-no-encrypted-key.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-encryption.xml-encryption/aes-no-encrypted-key/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: the maintainer, after w3c/epub-specs#3112
- Issue: [#673](https://github.com/veripublica/epub-test-books/issues/673)
- Other clauses: EPUB 3.4 `elemdef-encryption` (the twin set `epub-3.4/ocf/sec-encryption.xml-encryption/aes-no-encrypted-key`)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

OEBPS/content.xhtml is encrypted with AES-128-CBC, and META-INF/encryption.xml describes it with one EncryptedData that names its key (KeyName epub-test-books) and no EncryptedKey. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid under EPUB 3.3. Its encryption element must hold one or more EncryptedKey elements, and each EncryptedData refers to one. EPUB 3.4 makes EncryptedKey optional (w3c/epub-specs#3112), but that change applies to EPUB 3.4 only (w3c/epub-specs#3130); the same book under EPUB 3.4 is a separate, valid set.

## Question

`OEBPS/content.xhtml` is encrypted, and `META-INF/encryption.xml` has an `EncryptedData` for it but no `EncryptedKey`. Does a validator reject the book?

## Clause

EPUB 3.3, [`elemdef-encryption`](https://www.w3.org/TR/epub-33/#elemdef-encryption) (content model of `encryption`):

> EncryptedKey [1 or more]

EPUB 3.3, [`sec-encryption.xml-encryption`](https://www.w3.org/TR/epub-33/#sec-encryption.xml-encryption):

> An EncryptedKey element describes each encryption key used in the container, while an EncryptedData element describes each encrypted file. Each EncryptedData element refers to an EncryptedKey element, as described in XML Encryption.

EPUB 3.3, [`sec-container-metainf-encryption.xml`](https://www.w3.org/TR/epub-33/#sec-container-metainf-encryption.xml):

> Encrypted data replaces unencrypted data in an OCF abstract container.

## Expected result

Invalid. EPUB 3.3's content model for `encryption` asks for "EncryptedKey [1 or more]", and the section says that each `EncryptedData` "refers to an EncryptedKey element". This book's `encryption.xml` has an `EncryptedData` and no `EncryptedKey`.

The EPUB 3.4 draft changes the content model to "EncryptedKey [0 or more]" and drops the sentence that each `EncryptedData` refers to one ([w3c/epub-specs#3112](https://github.com/w3c/epub-specs/issues/3112), [#3114](https://github.com/w3c/epub-specs/pull/3114)). Asked whether that is also an erratum of EPUB 3.3, the Working Group answered that EPUB 3.3 is frozen and that the change applies to EPUB 3.4 only, from when 3.4 becomes a Recommendation ([w3c/epub-specs#3130](https://github.com/w3c/epub-specs/issues/3130)). So this set follows the EPUB 3.3 text, and the same book under EPUB 3.4 is the valid twin set `epub-3.4/ocf/sec-encryption.xml-encryption/aes-no-encrypted-key`.

Font obfuscation is a different case: EPUB 3.3 4.4.5 calls an obfuscated font "not technically encrypted data", asks only for an `EncryptedData`, and its own example has no `EncryptedKey`. The set `ocf/sec-font-obfuscation/font-obfuscated` stays valid for that reason.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.51.2 | `epubveri -i aes-no-encrypted-key.epub -u --advisory` | INFO RSC-004; VALID | `aes-no-encrypted-key.epubveri-0.51.2.txt` |
| epubcheck 5.4.0 | `epubcheck aes-no-encrypted-key.epub -u` | INFO RSC-004; VALID | `aes-no-encrypted-key.epubcheck-5.4.0.txt` |

Neither agrees with the expected result. epubveri: it accepts an `encryption.xml` with no `EncryptedKey`, as EPUB 3.4 allows. epubcheck: the same; its output begins "Validating using EPUB version 3.4 rules.", as it does for every EPUB 3 book.

- **epubveri: missed.** epubveri waits for EPUB 3.4, so no upstream issue. It applies one rule set to every EPUB 3 book, because nothing in a package tells EPUB 3.3 from EPUB 3.4: this book and its EPUB 3.4 twin both declare `version="3.0"`. Once EPUB 3.4 is published, its rule becomes epubveri's rule, and this set stays a difference.
- **epubcheck: missed.** No upstream issue.

INFO RSC-004 says the encrypted document is not checked. That does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/content.xhtml` is replaced by its AES-128-CBC encryption, as in `aes-encrypted-content` (`scripts/lib/miniaes.py`; fixed key and IV in `scripts/lib/ocfvariants.py`). `META-INF/encryption.xml` is added after `META-INF/container.xml`. It has one `EncryptedData` with `EncryptionMethod Algorithm="http://www.w3.org/2001/04/xmlenc#aes128-cbc"`, `KeyInfo` holding `KeyName` `epub-test-books`, and `CipherReference URI="OEBPS/content.xhtml"`, and no `EncryptedKey`. The entry is stored, not Deflate-compressed.

## History

- 2026-11-20: First version.
- 2026-11-30: Expected result changed from valid to invalid. The set had followed the EPUB 3.4 fix for EPUB 3.3 too; the Working Group answered that the fix applies to EPUB 3.4 only (w3c/epub-specs#3130). The EPUB 3.4 reading moved to its own set.
- 2026-11-30: epubveri mark explained: epubveri waits for EPUB 3.4.
