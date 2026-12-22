---
title: Strona WWW i linki – Dubas Booking
description: Osadź stronę rezerwacji na swojej stronie, uzupełniaj ją parametrami linku, używaj własnej domeny i zachowaj działanie linków Cal.com.
authors:
    - dubas s.c.
---

# Strona WWW i linki

## :material-code-tags: Osadzanie na Twojej stronie

Wklej jeden z poniższych fragmentów kodu na swoją stronę (w WordPressie użyj bloku **Własny HTML**). Zastąp `EMBED_SCRIPT_URL` adresem skryptu rezerwacji w Twoim EspoCRM, a `BOOKING_PAGE_URL` publicznym linkiem formularza. Jeśli nie znasz adresu skryptu, [skontaktuj się z nami](https://dubas.pro/form/contact):

=== "Osadzony"

    ```html
    <div id="booking"></div>
    <script src="EMBED_SCRIPT_URL"
            data-form="contact" data-target="#booking"></script>
    ```

=== "Przycisk z okienkiem"

    ```html
    <script src="EMBED_SCRIPT_URL"
            data-form="contact" data-mode="popup" data-button="Book a call"></script>
    ```

=== "Zwykły link"

    ```html
    <a href="BOOKING_PAGE_URL" target="_blank">Book a call</a>
    ```

Formularz automatycznie dopasowuje wysokość i działa od szerokości około 320 px. Na telefonach okienko otwiera się na pełnym ekranie.

| Atrybut | Opis |
|---|---|
| `data-form` | Kod formularza. |
| `data-type` | Kod typu rezerwacji – wybiera typ z góry. |
| `data-mode` | `inline` (domyślnie) lub `popup`. |
| `data-target` | Miejsce, w którym ma się pojawić osadzony formularz, np. `#booking`. |
| `data-button` | Tekst przycisku okienka. |
| `data-lang` | `pl` lub `en` – wymusza język. |
| `data-theme` | `light` lub `dark` – wymusza motyw. |
| `data-pass-query` | `1` – przekazuje do formularza parametry URL Twojej strony (np. `?email=`). |

!!! tip "Śledzenie konwersji"
    Po udanej rezerwacji strona otrzymuje zdarzenie `dubas:booked`, które możesz przekazać do Google Analytics lub Tag Managera. Nie zawiera ono danych osobowych.

Pamiętaj, aby wpisać swoją stronę w polu *Domains allowed to embed the form* formularza – zobacz [Formularze rezerwacji](booking-forms.md#consent-and-security).

## :material-link-variant: Linki i parametry

| Link | Otwiera |
|---|---|
| `…/Booking/{form}` | formularz rezerwacji |
| `…/Booking/{form}/{type}` | formularz z jednym typem rezerwacji wybranym z góry |
| `…/Booking/type/{type}` | typ rezerwacji bez formularza |

Formularz możesz wstępnie uzupełnić parametrami URL, na przykład:

```text
https://crm.example.com/api/v1/Booking/contact?email=john@example.com&name=John%20Smith&lang=en
```

| Parametr | Działanie |
|---|---|
| `firstName`, `lastName`, `name` | Imię i nazwisko klienta. |
| `email` | E-mail, wyświetlany tylko do odczytu. |
| `phone`, `company`, `reference`, `message` | Pozostałe dane klienta. |
| `lang`, `theme` | Wymusza język (`pl`/`en`) lub motyw (`light`/`dark`). |
| `date`, `month`, `tz` | Początkowy dzień, miesiąc lub strefa czasowa. |
| nazwa pola własnego | Uzupełnia to pole. |

### Linki z CRM

W szablonie e-mail dowolnego rekordu (na przykład szansy sprzedaży) `{{bookingLink 'contact' type='consultation'}}` tworzy osobisty link do rezerwacji. Rezerwacja dokonana przez ten link jest automatycznie powiązana z tym rekordem.

## :material-web: Własna domena { #your-own-domain }

Zamiast `https://crm.example.com/api/v1/Booking/contact` możesz używać adresu takiego jak `https://book.example.com/contact`:

1. Ustaw `publicBaseUrl` na `https://book.example.com` w [Ustawieniach](settings.md).
2. Skonfiguruj serwer WWW lub proxy tak, aby przekierowywał domenę na `https://crm.example.com/api/v1/Booking/`. Na przykład w nginx:

    ```nginx
    location / {
        proxy_pass https://crm.example.com/api/v1/Booking/;
        proxy_set_header Host crm.example.com;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
    ```

3. Ustaw `ipHeader` i `trustedProxies`, aby rozpoznawany był rzeczywisty adres IP klienta – zobacz [Ustawienia](settings.md#client-ip-behind-a-proxy).

Od tej chwili wszystkie linki generowane przez rozszerzenie używają Twojej domeny.

## :material-swap-horizontal: Przejście z Cal.com

Dotychczasowe linki Cal.com nadal działają. Link taki jak `https://book.example.com/team/sales/initial` otwiera formularz o kodzie `sales` i typ rezerwacji o kodzie `initial`. Obsługiwane są parametry `name`, `email`, `notes`, `month`, `date` i `duration`.

1. Utwórz formularze i typy rezerwacji z kodami używanymi w starych linkach.
2. Skieruj starą domenę rezerwacji na EspoCRM, jak opisano w sekcji [Własna domena](#your-own-domain).
3. Zastąp fragmenty kodu osadzania Cal.com powyższym kodem.
