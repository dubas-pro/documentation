---
description: "How to configure a KSeF test profile in EspoCRM with the Dubas KSeF Integration: generate a token in the KSeF test environment and use test NIPs."
---

## :material-download-box: How to configure test profile?

!!! warning "Tokens work only until the end of 2026"
    This guide uses a token, which is the quickest way to try the test environment. From 2027 KSeF will stop accepting tokens, also in the test environment. For anything that should keep working, use a [certificate](./authorization.md#how-to-generate-ksef-certificates).

1. Go to [test environment](https://ap-test.ksef.mf.gov.pl/web/login).
2. Click on `Zaloguj uwierzytelnieniem testowym`.
3. Enter any test NIP number into fields `NIP firmy` and `Numer NIP`.
4. Click `Uwierzytelnij do aplikacji testowej`.
5. Click on `Tokeny` tab on right side and choose `Generuj token`.
6. Enter description of a token and choose two permissions: `wystawianie faktur` and `przeglądanie faktur`.
7. Click on `Generuj token`.
8. Copy generated token and go to EspoCRM.
9. Go to **Administration** section.
10. Search for "KSeF Settings" and click on it.
11. Create new KSeF Profile based on instruction from [Overview](./index.md).

Examples of test NIP's:

- 3771051646
- 5268922454
- 3771051646
- 1136663367
- 3948256357
- 5268922454
- 3760221240
- 3760221240
