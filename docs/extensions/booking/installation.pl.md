---
title: Instalacja i szybki start – Dubas Booking
description: Zainstaluj Dubas Booking i utwórz pierwszą stronę rezerwacji w około dziesięć minut.
authors:
    - dubas s.c.
---

# Instalacja i szybki start

## :material-package-variant-closed: Instalacja

1. Przejdź do **Administracja → Rozszerzenia**, wgraj paczkę otrzymaną od nas i kliknij **Instaluj**.
2. Przejdź do **Administracja → Wyczyść pamięć podręczną**, a następnie **Administracja → Przebuduj**.
3. W **Administracja → Zaplanowane zadania** sprawdź, czy zadanie **Sync calendar sources** jest aktywne.

Aby zaktualizować rozszerzenie, zainstaluj nową paczkę na starej i ponownie uruchom **Wyczyść pamięć podręczną** oraz **Przebuduj**. Twoje dane i ustawienia zostaną zachowane.

!!! warning "Paczki z częściową aktualizacją"
    Jeśli otrzymasz paczkę zawierającą tylko zmienione pliki (na przykład `…-changes.zip`), **nie** instaluj jej przez *Rozszerzenia*. Rozpakuj ją do katalogu głównego EspoCRM, nadpisując pliki, a następnie uruchom Wyczyść pamięć podręczną i Przebuduj.

## :material-clipboard-check-outline: Po instalacji { #after-installation }

- [ ] **Administracja → Integracje → Jwt** – włączona, z ustawionym sekretem.
- [ ] **Role** – administratorzy mają dostęp do *Booking Type* i *Booking Form*, a użytkownicy do własnych rekordów *Calendar Source*.
- [ ] **Menedżer układów → Call** (oraz **Meeting**) – dodaj pola rezerwacji, które chcesz widzieć, np. *Booking type*, *Booking email*, *Booking phone*, *What is it about*. Rozszerzenie nie zmienia Twoich układów.
- [ ] Ustaw linki do regulaminu i polityki prywatności (krok 4 poniżej).

!!! tip "Sekret Jwt"
    Wszystkie linki wysyłane klientom są podpisywane sekretem Jwt. Jego późniejsza zmiana unieważnia wszystkie wysłane już linki.

## :material-calendar-plus: Krok 1 – utwórz typ rezerwacji

Przejdź do **Booking Types → Create**:

| Field | Przykład |
|---|---|
| Name | Konsultacja |
| Code | `consultation` |
| Duration (min) | 30 |
| Approval | Automatic |
| Available users | osoby, które obsługują te rozmowy |
| Allowed contact methods | Phone call, Microsoft Teams |

## :material-form-select: Krok 2 – utwórz formularz rezerwacji

Przejdź do **Booking Forms → Create**:

| Field | Przykład |
|---|---|
| Name | Strona WWW |
| Code | `contact` |
| Title | Umów rozmowę z nami |
| Booking types | Konsultacja |

Zapisz i otwórz **Public link**, na przykład `https://crm.example.com/api/v1/Booking/contact`.

## :material-calendar-sync-outline: Krok 3 – podłącz kalendarze (opcjonalnie)

Każdy użytkownik może dodać [źródło kalendarza](calendar-sources.md), aby zajęte godziny z Google, Outlook lub iCloud blokowały terminy. Bez niego używane są godziny pracy i kalendarz użytkownika w EspoCRM.

## :material-file-sign: Krok 4 – ustaw linki do zgód

Dodaj do `data/config.php`:

```php
'dubasBooking' => [
    'termsUrl' => 'https://example.com/terms',
    'privacyUrl' => 'https://example.com/privacy-policy',
],
```

Każdy formularz może je nadpisać na karcie *Consent and security*.

## :material-test-tube: Krok 5 – wykonaj testową rezerwację

Otwórz publiczny link, wybierz termin i wyślij formularz. W CRM znajdziesz nowe **połączenie (Call)** przypisane do wolnego użytkownika, a klient będzie powiązany z istniejącym Kontaktem lub Potencjalnym klientem albo jako nowy Potencjalny klient.

!!! tip "Testowanie kilku rezerwacji z rzędu"
    Domyślnie z jednego adresu IP można dokonać 5 rezerwacji na godzinę. Na czas testów dodaj swój adres IP do `rateLimitWhitelist` – zobacz [Ustawienia](settings.md#rate-limits).
