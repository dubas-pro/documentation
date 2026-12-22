---
description: "Jak skonfigurować profil testowy KSeF w EspoCRM z Integracją Dubas KSeF: wygeneruj token w środowisku testowym KSeF i użyj testowych NIP-ów."
---

## :material-download-box: Jak skonfigurować profil testowy?

!!! warning "Tokeny działają tylko do końca 2026 r."
    Ta instrukcja korzysta z tokena, bo to najszybszy sposób, żeby wypróbować środowisko testowe. Od 2027 r. KSeF przestanie przyjmować tokeny, także w środowisku testowym. Jeśli profil ma działać dłużej, użyj [certyfikatu](./authorization.md#jak-wygenerowac-certyfikaty-ksef).

1. Przejdź do [środowiska testowego](https://ap-test.ksef.mf.gov.pl/web/login).
2. Kliknij „Zaloguj uwierzytelnieniem testowym”.
3. Wprowadź dowolny testowy numer NIP w polach `NIP firmy` i `Numer NIP`.
4. Kliknij „Uwierzytelnij do aplikacji testowej”.
5. Przejdź do zakładki `Tokeny` po prawej stronie i wybierz `Generuj token`.
6. Wprowadź opis tokena i wybierz dwa uprawnienia: `wystawianie faktur` oraz `przeglądanie faktur`.
7. Kliknij `Generuj token`.
8. Skopiuj wygenerowany token i przejdź do EspoCRM.
9. Przejdź do sekcji **Administration**.
10. Wyszukaj „KSeF Settings” i kliknij w wynik.
11. Utwórz nowy profil KSeF zgodnie z instrukcjami w [Przeglądzie](./index.md).

Przykładowe testowe NIP-y:

- 3771051646
- 5268922454
- 3771051646
- 1136663367
- 3948256357
- 5268922454
- 3760221240
- 3760221240
