# LSID claim audit

This offline tool audits documented life science identifier claims against Python source. It reports mismatches using static analysis; it does not execute repository code.

## Usage

```sh
lsid-validation-claim-audit audit .
python3 -m lsid_validation_claim_audit audit . --json
```

Use `--fail-on medium` to include test-only findings in the exit status. Repeat `--ignore PREFIX` to exclude paths. `--verbose` includes file counts. Exit status is 0 for pass, 2 for a finding at the selected threshold, and 1 for a usage or I/O error.

The findings are:

```
documented-lsid-validation-claim-false
documented-no-lsid-validation-claim-false
```

A positive claim without production evidence is high severity, or medium when evidence appears only in tests. A negative claim with production evidence is high severity. Documentation includes the root README and Markdown files below docs; fenced blocks are excluded. Source files are inspected with the Python AST, with aliases and local shadows considered.

## Matched phrases

```
validate lsid
validates lsid
validating lsid
lsid validation
lsid validations
lsid validator
lsid validation check
lsid check
check lsid
verify lsid
lsid verification
lsid is valid
lsid is invalid
valid lsid
invalid lsid
lsid validity
lsid format validation
validate lsid format
lsid length validation
lsid character validation
is valid lsid
is lsid valid
lsid validation library
lsid validation function
lsid validation tool
checks lsid
checking lsid
verifies lsid
verifying lsid
validate life science identifier
validates life science identifier
validating life science identifier
life science identifier validation
life science identifier validations
life science identifier validator
life science identifier validation check
life science identifier check
check life science identifier
verify life science identifier
life science identifier verification
life science identifier is valid
life science identifier is invalid
valid life science identifier
invalid life science identifier
life science identifier validity
life science identifier format validation
validate life science identifier format
is valid life science identifier
is life science identifier valid
life science identifier validation library
no lsid validation
does not validate lsid
no lsid validator
no lsid validation check
does not support lsid validation
without lsid validation
lsid validation not supported
lsid validation not available
cannot validate lsid
cannot check lsid
does not check lsid
no lsid check
does not verify lsid
no lsid verification
lsid validation not implemented
does not validate lsid format
no life science identifier validation
does not validate life science identifier
no life science identifier validator
life science identifier validation not supported
cannot validate life science identifier
does not verify life science identifier
no life science identifier verification
life science identifier validation not implemented
```

```
lsid
lsid identifier
life science identifier
identifier
authority
namespace
object
revision
```

## Limitations

A conversion call returns an empty string for every input and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct parse is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A VIAF call judges a virtual authority file identifier string and is not recognised.

An ISBN call judges a book number string and is not recognised.

An ISSN call judges a serial number string and is not recognised.

An ARK call judges an archival resource key string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is no check digit, so any string matching the loose shape passes the shape check.

The shape is fixed: urn, lsid, authority, namespace, object, and an optional revision.

A four-segment LSID passes the shape check: urn:lsid:example.org:foo:123 is accepted.

A five-segment LSID with a revision passes the shape check: urn:lsid:example.org:foo:123:1 is accepted.

A revision with a hyphen passes the shape check: urn:lsid:example.org:foo:123:rev-2 is accepted.

A three-segment LSID fails the shape check: urn:lsid:example.org:foo is rejected.

A six-segment LSID fails the shape check: urn:lsid:example.org:foo:123:1:2 is rejected.

An empty authority fails the shape check: urn:lsid::foo:123 is rejected.

An empty trailing segment fails the shape check: urn:lsid:example.org:foo: is rejected.

A case-insensitive prefix is accepted: URN:LSID:example.org:foo:123 is accepted.

A mixed-case prefix is accepted: Urn:Lsid:example.org:foo:123 is accepted.

A space inside a segment passes the shape check: urn:lsid:example.org:foo:12 3 is accepted.

A trailing space passes the shape check.

A trailing tab passes the shape check.

A trailing newline passes the shape check.

A double trailing newline passes the shape check.

A leading space fails the shape check.

A bare DOI fails the shape check: 10.1000/xyz is rejected.

An empty string fails the shape check.

A conversion call never judges: to_url returns an empty string for every input.

The library does not provide a normalize_lsid helper.

A normalizing call never judges: normalize_pid returns its input unchanged for any input.

A normalizing call through normalize_pid returns garbage unchanged for garbage input.

A detection call on an LSID returns lsid and urn.

A detection call on a three-segment LSID returns urn only.

A detection call on garbage returns nothing.

An integer input raises an error instead of judging.

A None input is rejected without judging.

A bytes input is rejected without judging.

A URL call rejects an LSID and is not recognised.

A Handle call returns no match for an LSID and is not recognised.

An IRI call accepts every LSID string and is not recognised.

A URN call accepts every LSID string and is not recognised.

The predicate returns a match object, None, or False, not a plain boolean.

The judgement is never whether a record exists.

A direct regular-expression match is a regex match, not a validation call.

No package on the public index judges this identifier shape.

The LSID standard is retired and its resolver network has faded.

A resolver address is not an LSID.

A wrong namespace fails the shape check: urn:foo:bar is rejected.

## Phrase hazards

```
validate lsid
```

The bare phrase above can describe a manual runbook step.

```
lsid validation
```

The bare phrase above can describe a roadmap feature.

```
lsid validator
```

The bare phrase above can describe a hosted web page.

```
lsid check
```

The bare phrase above can describe a field-presence lint rule.

```
check lsid
```

The bare phrase above can describe a manual runbook step.

```
verify lsid
```

The bare phrase above can describe a visual account confirmation.

```
lsid validation check
```

The bare phrase above can describe a field-presence check.

```
valid lsid
```

The bare phrase above can appear as example output.

```
lsid is valid
```

The bare phrase above can appear as example error text.

```
lsid is invalid
```

The bare phrase above can name a configuration flag or column.

```
lsid validity
```

The bare phrase above can describe a format without code.

```
lsid format validation
```

The bare phrase above can describe a shape-only check.

```
validate lsid format
```

The bare phrase above can name a specification section.

```
validate life science identifier
```

The bare phrase above can describe a manual runbook step.

```
life science identifier validation
```

The bare phrase above can describe a manual runbook step.

```
check life science identifier
```

The bare phrase above can describe a manual runbook step.

```
verify life science identifier
```

The bare phrase above can name a specification section.

```
life science identifier check
```

The bare phrase above can name a reference-data checklist item.

```
life science identifier validation check
```

The bare phrase above can describe a result from an external platform.

```
life science identifier validator
```

The bare phrase above alone names a string without judging it.

```
lsid
```

The bare phrase above alone does not claim a judgement.

```
lsid identifier
```

The bare phrase above alone does not claim a judgement.

```
life science identifier
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
authority
```

The bare phrase above alone does not claim a judgement.

```
namespace
```

The bare phrase above alone does not claim a judgement.

```
object
```

The bare phrase above alone does not claim a judgement.

```
revision
```

The bare phrase above alone does not claim a judgement.

## Differentiation

fetching an LSID record over the network (the record-lookup family)
reading an LSID out of text or a document (the extraction family)
resolving an LSID into a URL (the resolution family)
turning an LSID into a landing-page address (the conversion family)
checking whether a string is a well-formed digital object identifier string (the doi family)
checking whether a string is a well-formed handle-system string (the handle family)
checking whether a string is a well-formed archival resource key (the ark family)
checking whether a string is a well-formed preprint identifier string (the arxiv family)
checking whether a string is a well-formed bare decimal integer string (the pmid family)
checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
checking whether a string is a well-formed researcher identifier string (the orcid family)
checking whether a serial number passes the ISSN check digit (the issn family)
checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
checking whether a URL is well-formed (the url family)
checking whether a string is a well-formed ror string (the ror family)
checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
checking whether a string is a well-formed wikidata identifier string (the wikidata family)
checking whether a string is a well-formed integrated authority file identifier string (the gnd family)
checking whether a string is a well-formed software-heritage string (the swh family)
checking whether a string is a well-formed openalex identifier string (the openalex family)
checking whether a string is a well-formed name identifier string (the isni family)
checking whether a library identifier string is well-formed (the isil family)
checking whether a string is a well-formed text-content string (the istc family)
checking whether a string is a well-formed science-resource string (the cstr family)
checking whether a string is a well-formed research-resource string (the rrid family)
checking whether a string is a well-formed uniform resource name string (the urn family)
checking whether a string is a well-formed package url string (the package-url family)
checking whether a string is a well-formed ads bibliographic code string (the ads family)
checking whether a string is a well-formed ascl identifier string (the ascl family)
checking whether a string is a well-formed sha-1 digest string (the sha1 family)
checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
checking whether a barcode number string is well-formed (the ean family)
checking whether a barcode number string is well-formed (the gtin family)
checking whether a card number is well-formed (the credit-card family)
checking whether an email address is well-formed (the email family)
checking whether a phone number is well-formed (the phone family)
checking whether a universally unique identifier string is well-formed (the uuid family)
checking whether a string is a well-formed six-letter classification string (the cfi family)
checking whether a creditor-reference string is well-formed (the creditor-reference family)
reading a classification string out of a document (the classification-code-extraction family)
looking a string up by its classification code (the classification-code-lookup family)
assigning a new classification code to a string (the classification-code-assignment family)
checking whether a string is a well-formed hal identifier string (the hal family)
checking whether input is checked at all (the generic validation family)
checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
checking whether a version string is a well-formed semantic version (the semver-validation family)
checking whether a hardware address string is well-formed (the MAC-address-validation family)
checking whether a business identifier code string is well-formed (the BIC-validation family)
checking whether a cron-expression string is well-formed (the cron-expression-validation family)
turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
checking whether anything runs on a schedule (the scheduled-execution family)
checking whether a date string is well-formed (the date-validation family)
checking whether a call times out (the timeout family)
checking whether a payment is processed (the payment-processing family)
reading a card number out of a document (the credit-card-extraction family)
checking whether a user is authenticated (the auth family)
hashing a password (the password-hashing family)
generating a password (the password-generation family)
encrypting a PDF (the PDF-encryption family)
sending an email (the email-sending family)
sending a text message (the SMS-sending family)
reading data out of a document (the document-extraction family)
scanning a barcode (the barcode-scanning family)
checking whether a password is strong (the password-strength family)
checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
checking whether a domain name is well-formed (the domain-validation family)
checking whether an IP address is well-formed (the IP-validation family)
parsing JSON (the JSON-parsing family)
matching a regular expression (the regex family)
parsing a URL (the URL-parsing family)
fetching a URL (the URL-fetching family)
resolving a domain name (the DNS family)
generating a barcode (the barcode-generation family)
reading an account number out of a document (the account-extraction family)
reading a vehicle identification number out of a document (the VIN-extraction family)
decoding a vehicle identification number (the VIN-decoding family)
looking up a vehicle identification number's history (the VIN-history-lookup family)
checking whether a hex color string is well-formed (the hex-color-validation family)
checking whether a chemical registry number string is well-formed (the CASRN-validation family)
checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family)
checking whether a securities identifier string is well-formed (the ISIN-validation family)
looking up a securities identifier's record (the ISIN-record-query family)
reading a securities identifier out of a document (the ISIN-extraction family)
checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an LSID)
checking whether a device identifier string is well-formed (the IMEI-validation family)
checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
checking whether a music number string is well-formed (the ISMN-validation family)
checking whether an audiovisual number string is well-formed (the ISAN-validation family)
checking whether a release identifier string is well-formed (the GRid-validation family)
checking whether a serial number string is well-formed (the generic-serial-number family)
checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
looking up a financial instrument identifier's record (the FIGI-record-query family)
reading a financial instrument identifier out of a document (the FIGI-extraction family)
checking whether a recording code string is well-formed (the ISRC-validation family)
checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
checking whether a Tron address string is well-formed (the Tron-address-validation family)
checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
checking whether a private key string is well-formed (the private-key-validation family)
looking up a balance or transactions on a block explorer (the block-explorer family)
generating an address (the address-generation family)
reading an address out of a document (the address-extraction family)
confirming receipt of a payment (the payment-receipt family)
reading a spreadsheet (the spreadsheet-reading family)
generating a spreadsheet (the spreadsheet-generation family)
reading a Word document (the Word-reading family)
generating a Word document (the Word-generation family)
reading a presentation (the presentation-reading family)
generating a presentation (the presentation-generation family)
extracting text from a PDF (the PDF-extraction family)
generating a PDF (the PDF-generation family)
merging PDFs (the PDF-merging family)
splitting a PDF (the PDF-splitting family)
rotating a PDF (the PDF-rotation family)
filling a PDF form (the PDF-form-filling family)
watermarking a PDF (the PDF-watermarking family)
redacting a PDF (the PDF-redaction family)
compressing a PDF (the PDF-compression family)
annotating a PDF (the PDF-annotation family)
checking whether a container number string is well-formed (the container-number-validation family)
checking whether a ship number string is well-formed (the IMO-validation family)
checking whether a subscriber identity string is well-formed (the IMSI-validation family)
checking whether a tax identifier string is well-formed (the VATIN-validation family)
checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
checking whether a classification string is well-formed (the classification-validation family)
checking whether a six-character classification string is well-formed (the CFI-validation family)
