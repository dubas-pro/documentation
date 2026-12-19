---
title: Formularze rezerwacji – Dubas Booking
description: Określ, jak prezentowane są typy rezerwacji – teksty, pola, wygląd, zgody i osadzanie.
authors:
    - dubas s.c.
---

# Formularze rezerwacji

Formularz rezerwacji decyduje, *jak* typy rezerwacji są prezentowane klientom. Formularze tworzysz w **Booking Forms**. Rekord ma cztery karty.

## :material-cog-outline: Ogólne

| Pole | Opis |
|---|---|
| Name, Code | Kod jest częścią linku, np. `…/Booking/contact`. |
| Active | Nieaktywny formularz jest niedostępny. |
| Title, Intro text, Message after booking | Teksty wyświetlane na stronie rezerwacji. |
| Booking types | Typy oferowane przez formularz. Puste = wszystkie publiczne typy. |
| Users | Opcjonalnie ogranicza, którzy użytkownicy mogą otrzymywać rezerwacje z tego formularza. |

## :material-form-textbox: Pola formularza

| Pole | Opis |
|---|---|
| Visible fields | Telefon, firma, numer referencyjny, „What is it about”, sposób kontaktu, goście, dodatkowe informacje. Imię i nazwisko oraz e-mail są zawsze widoczne. |
| Required fields | Które z widocznych pól są obowiązkowe. |
| Confirm email | Klient wpisuje adres dwukrotnie. Domyślnie włączone. |
| Custom fields (JSON) | Własne pola, zobacz poniżej. |

### Pola własne

Własne pola dodajesz w formacie JSON. Odpowiedzi trafiają do opisu rezerwacji i mogą też zostać skopiowane do pola rezerwacji lub nowo utworzonego Potencjalnego klienta:

```json
[
  {"name": "taxId", "label": {"en_US": "Tax ID", "pl_PL": "NIP"}, "type": "varchar", "saveTo": "Lead.cTaxId"},
  {"name": "size", "label": "Company size", "type": "enum", "required": true, "options": ["1-10", "11-50", "51+"]}
]
```

Dostępne typy: `varchar`, `text`, `enum`, `bool`, `int`, `url`. Istniejące Kontakty i Potencjalni klienci nigdy nie są nadpisywani.

## :material-palette-outline: Wygląd

| Pole | Opis |
|---|---|
| Accent color | Główny kolor strony i przycisków w e-mailach. |
| Default language | Automatyczny (polski dla przeglądarek w języku polskim, w pozostałych przypadkach angielski), polski lub angielski. |
| Time format | Automatyczny, 24h lub 12h. |
| Colors – light / dark theme | Opcjonalne kolory dla każdego motywu. Puste pola przyjmują wartości domyślne. |

## :material-shield-check-outline: Zgody i bezpieczeństwo { #consent-and-security }

| Pole | Opis |
|---|---|
| Terms link, Privacy policy link | Nadpisują globalne linki dla tego formularza. |
| Consent in the form | Zawsze, tylko gdy linki są ustawione, lub nigdy. |
| Captcha | Wbudowana niewidoczna weryfikacja (domyślnie), Cloudflare Turnstile, hCaptcha, reCAPTCHA lub brak. |
| Domains allowed to embed the form | Jedna domena w wierszu, np. `https://example.com`. **Puste = dowolna strona.** |
| Send emails to the client | E-maile wysyłane przez samo rozszerzenie. Zwykle wyłączone – zobacz [E-maile](emails.md). |

!!! warning "Wpisz swoje domeny"
    Gdy lista *Domains allowed to embed the form* jest pusta, każda strona może osadzić Twój formularz. Wpisz własne domeny, aby temu zapobiec.

## :material-format-list-checks: Jeden formularz, kilka typów

Formularz z kilkoma typami wyświetla wybór typu. Aby otworzyć go z jednym typem wybranym z góry, dodaj kod typu do linku: `…/Booking/contact/consultation`.
