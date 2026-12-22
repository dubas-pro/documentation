---
title: Integracja Dubas KSeF dla EspoCRM
description: "Integracja Dubas KSeF dla EspoCRM: pobieranie faktur zakupowych z KSeF, wysyłka faktur i korekt z Sales Pack, certyfikaty KSeF i tryb Offline24."
authors:
  - dubas s.c.
---

# Integracja Dubas KSeF

!!! tip "Zakup, cena i demo"
    [KSeF Integration w devcrm.it](https://devcrm.it/pl/product/ksef/?ref=docs) · Wymaga EspoCRM 9.3.0+, Sales Pack 4.x+

![Integracja Dubas KSeF](../../images/ksef.png)

## :material-information-outline: Informacje ogólne

Integracja Dubas KSeF to dedykowane rozszerzenie, które umożliwia płynną komunikację między EspoCRM a Krajowym Systemem e-Faktur (KSeF). Dzięki temu rozszerzeniu możesz automatycznie pobierać faktury od kontrahentów z KSeF bezpośrednio do EspoCRM, a także wysyłać własne faktury i faktury korygujące do KSeF z wykorzystaniem funkcji Sales Pack. To rozwiązanie usprawnia zarządzanie dokumentami finansowymi i zapewnia bezpieczną oraz wydajną obsługę w Twoim CRM.

!!! danger "Koniec autoryzacji tokenem w 2027 r."
    Od 2027 r. KSeF przestanie przyjmować autoryzację tokenem. Jeśli któryś profil KSeF nadal łączy się tokenem, przełącz go na certyfikat przed końcem 2026 r., inaczej przestanie wysyłać i pobierać faktury. Zobacz [Autoryzacja](./authorization.md#jak-wygenerowac-certyfikaty-ksef).

!!! info "Co nowego w 4.0.0"
    * Faktury zakupowe są zapisywane jako [wydatki i korekty wydatków](./purchases.md) z Sales Pack, z płatnościami, rozliczeniami i saldami dostawców.
    * Stare Wydatki są [automatycznie przenoszone do nowych wydatków](./purchases.md#przeniesienie-starych-wydatkow) po aktualizacji.
    * [Rodzaje kosztów](./purchases.md#rodzaje-kosztow) dla paragonów, podatków i ZUS.
    * [Numer KSeF w tytule przelewu](./purchases.md#numer-ksef-w-tytule-przelewu) i identyfikatory zbiorcze do płatności za kilka faktur.
    * [Płatność za kilka wydatków jednym przelewem](./purchases.md#kilka-faktur-jednym-przelewem) – płatność jest tworzona i rozliczana automatycznie.
    * Data zapłaty uzupełnia się sama, gdy wydatek zostanie w całości opłacony.
    * [Odrzucanie i przywracanie](./purchases.md#odrzucanie-wydatku-lub-korekty) wydatków i korekt.
    * [Dashlety finansowe](./finance-dashlets.md): podsumowanie, wykres miesięczny, należności i zobowiązania, trendy, prognoza przepływów, wiekowanie, VAT miesięcznie, najwięksi kontrahenci, struktura kosztów, tempo płatności i stan KSeF.
    * [ZUS i podatki osobno](./finance-dashlets.md#zus-i-podatki) od kosztów operacyjnych, z wynikiem przed nimi i po nich.

!!! info "Co nowego w 3.0.0"
    * [Faktury korygujące](./credit-notes.md) można wysyłać do KSeF.
    * [Tryb offline](./offline.md): faktury są wystawiane także wtedy, gdy KSeF jest niedostępny, i automatycznie dosyłane później.
    * [Podgląd KSeF](./invoices.md#podglad-przed-wysyka): sprawdzenie faktury lub korekty przed wysyłką do KSeF.
    * Więcej sprawdzeń przed wysyłką – błędne faktury zatrzymują się w EspoCRM. Zobacz [Zarządzanie fakturami](./invoices.md).
    * Nowy typ identyfikatora podatkowego **Osoba prywatna** dla faktur dla konsumentów. Zobacz [Konta](./accounts.md).
    * Ochrona przed duplikatami w [Wydatkach](./expenses.md).
    * Automatyczny status Opłacona / Rozliczona po pełnym rozliczeniu faktur i faktur korygujących.
    * [Pakiet dokumentów](./download-documents.md) zawiera faktury korygujące i Urzędowe Poświadczenia Odbioru (UPO).

### Najważniejsze funkcje

!!! warning "Ten produkt jest nowy!"
    Zarówno to rozszerzenie, jak i system KSeF są stosunkowo nowe, dlatego mogą pojawiać się aktualizacje oraz zmiany krajowych standardów. Zobowiązujemy się dostosowywać integrację do tych zmian i wspierać indywidualne przypadki użycia, aby zapewnić ciągłą kompatybilność oraz niezawodność.

* **Pełne bezpieczeństwo danych:** Wszystkie Twoje dane pozostają bezpieczne w instancji EspoCRM. Komunikacja odbywa się bezpośrednio między Twoim CRM a systemem KSeF. Nasza integracja nie przekazuje danych finansowych ani danych klientów do podmiotów trzecich.
* **Automatyczne pobieranie faktur:** Integracja automatycznie pobiera z KSeF faktury wystawione przez Twoich kontrahentów zgodnie z ustawionym harmonogramem i preferencjami.
* **Dokumenty zakupowe:** Pobrane faktury są zapisywane jako wydatki i korekty wydatków z Sales Pack, gotowe do płatności i rozliczeń. Paragony, podatki i inne koszty możesz też wprowadzać ręcznie.
* **Ręczna synchronizacja:** W każdej chwili możesz ręcznie uruchomić pobieranie faktur z KSeF.
* **Bezpośrednie wystawianie faktur:** Wysyłaj faktury i faktury korygujące wystawione w Sales Pack EspoCRM bezpośrednio do systemu KSeF.

### :material-map-marker-distance: Plan rozwoju

* :material-checkbox-marked-outline: Autoryzacja certyfikatami (wymagana przed 2027 r.).
* :material-checkbox-marked-outline: Obsługa rachunków bankowych.
* :material-checkbox-marked-outline: Obsługa wielu schematów KSeF.
* :material-checkbox-marked-outline: Obsługa faktur korygujących.
* :material-checkbox-marked-outline: Faktury zakupowe jako wydatki (rachunki dostawców Sales Pack).
* :material-checkbox-blank-outline: Obsługa korekt zwiększających (Debit Notes).
* :material-checkbox-blank-outline: Korekty zbiorcze za okres.
* :material-checkbox-marked-outline: Tryb offline24 z automatycznym dosyłaniem do KSeF (wymaga certyfikatu Offline).
* :material-checkbox-blank-outline: Tryby awaryjne (awaria KSeF ogłoszona przez Ministerstwo Finansów).
* :material-checkbox-blank-outline: Obsługa wsadowego przetwarzania wystawiania faktur.

---

## :material-playlist-check: Wymagania

* EspoCRM w wersji **9.3.0** lub nowszej.
* Sales Pack w wersji **4.x** lub nowszej.
* PHP (dla web i cli) w wersji **8.4** lub nowszej.

---

## :material-book-plus-multiple: Jak zacząć?

1. Kup i zainstaluj **[rozszerzenie Sales Pack](https://dubas.pro/link/sp)**
2. Zainstaluj rozszerzenie KSeF
3. [Skonfiguruj profil KSeF](./profiles.md#how-to-configure-a-ksef-profile)
4. [Skonfiguruj automatyczne pobieranie faktur przychodzących](#jak-skonfigurowac-zadanie-cron-ksef)
5. [Dodaj opcjonalne pola do faktur](./invoices.md#how-to-set-additional-params-for-invoice)
6. [Ustaw typ identyfikatora podatkowego swoich klientów](./accounts.md) – dla konsumentów wybierz **Osoba prywatna**

**[Teraz możesz wystawić swoją pierwszą fakturę!](./invoices.md#how-to-issue-invoice-via-ksef)**

## :material-cog-sync-outline: Jak skonfigurować zadanie cron KSeF

1. Przejdź do sekcji **Administracja**.
2. Kliknij **Zaplanowane zadania**.
3. Utwórz nowe zaplanowane zadanie.
4. Wybierz zadanie `Get Invoices From Ksef`.
5. Kliknij **Zapisz**.

Domyślnie to zadanie automatycznie pobiera faktury przychodzące z KSeF co **5 minut** dla wszystkich aktywnych profili.

!!! note "Codzienne sprawdzanie"
    Zalecamy skonfigurowanie dodatkowego zaplanowanego zadania o nazwie **Daily Fetch Of Expenses From KSeF** (pobiera faktury zakupowe jako wydatki). Prawidłowy harmonogram to `0 0 * * *`, czyli o 00:00.

---

## :material-server-network: Środowiska KSeF

* **Production:** [https://ap.ksef.mf.gov.pl/web/](https://ap.ksef.mf.gov.pl/web/)
* **Demo:** [https://ap-demo.ksef.mf.gov.pl/web/](https://ap-demo.ksef.mf.gov.pl/web/)
* **Test:** [https://ap-test.ksef.mf.gov.pl/web/](https://ap-test.ksef.mf.gov.pl/web/)

---

## :material-link-variant: Powiązane artykuły

* [Zarządzanie fakturami](./invoices.md)
* [Faktury korygujące w KSeF](./credit-notes.md)
* [Tryb offline](./offline.md)
* [Jak pobrać paczkę z dokumentami finansowymi](./download-documents.md)
* [Jak skonfigurować profil dla środowiska testowego KSeF](./test-profile.md)
* [Jak zarządzać rachunkami i numerami NIP](./accounts.md)
* [Dokumenty zakupowe](./purchases.md)
* [Wydatki (archiwum, przed 4.0.0)](./expenses.md)

!!! tip "Zakup, cena i demo"
    [KSeF Integration w devcrm.it](https://devcrm.it/pl/product/ksef/?ref=docs) · Wymaga EspoCRM 9.3.0+, Sales Pack 4.x+
