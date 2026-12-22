---
title: Website und Links – Dubas Booking
description: Betten Sie die Buchungsseite auf Ihrer Website ein, füllen Sie sie über Link-Parameter vor, nutzen Sie Ihre eigene Domain und behalten Sie funktionierende Cal.com-Links.
authors:
    - dubas s.c.
---

# Website und Links

## :material-code-tags: Einbettung auf Ihrer Website

Fügen Sie eines dieser Snippets in Ihre Seite ein (in WordPress über einen Block **Individuelles HTML**). Ersetzen Sie `EMBED_SCRIPT_URL` durch die Adresse des Buchungsskripts in Ihrem EspoCRM und `BOOKING_PAGE_URL` durch den öffentlichen Link des Formulars. Wenn Sie die Skriptadresse nicht kennen, [kontaktieren Sie uns](https://dubas.pro/form/contact):

=== "Eingebettet"

    ```html
    <div id="booking"></div>
    <script src="EMBED_SCRIPT_URL"
            data-form="contact" data-target="#booking"></script>
    ```

=== "Popup-Schaltfläche"

    ```html
    <script src="EMBED_SCRIPT_URL"
            data-form="contact" data-mode="popup" data-button="Book a call"></script>
    ```

=== "Einfacher Link"

    ```html
    <a href="BOOKING_PAGE_URL" target="_blank">Book a call</a>
    ```

Das Formular passt seine Höhe automatisch an und funktioniert ab einer Breite von etwa 320 px. Auf Smartphones öffnet sich das Popup im Vollbild.

| Attribut | Beschreibung |
|---|---|
| `data-form` | Code des Formulars. |
| `data-type` | Code des Buchungstyps – wählt den Typ vorab aus. |
| `data-mode` | `inline` (Standard) oder `popup`. |
| `data-target` | Wo das eingebettete Formular platziert wird, z. B. `#booking`. |
| `data-button` | Text der Popup-Schaltfläche. |
| `data-lang` | `pl` oder `en` – erzwingt die Sprache. |
| `data-theme` | `light` oder `dark` – erzwingt das Design. |
| `data-pass-query` | `1` – übergibt die URL-Parameter Ihrer Seite (z. B. `?email=`) an das Formular. |

!!! tip "Conversions messen"
    Nach einer erfolgreichen Buchung erhält die Seite ein `dubas:booked`-Ereignis, das Sie an Google Analytics oder den Tag Manager weitergeben können. Es enthält keine personenbezogenen Daten.

Denken Sie daran, Ihre Website im Feld *Domains allowed to embed the form* des Formulars einzutragen – siehe [Buchungsformulare](booking-forms.md#consent-and-security).

## :material-link-variant: Links und Parameter

| Link | Öffnet |
|---|---|
| `…/Booking/{form}` | das Buchungsformular |
| `…/Booking/{form}/{type}` | das Formular mit einem vorausgewählten Buchungstyp |
| `…/Booking/type/{type}` | einen Buchungstyp ohne Formular |

Sie können das Formular über URL-Parameter vorausfüllen, zum Beispiel:

```text
https://crm.example.com/api/v1/Booking/contact?email=john@example.com&name=John%20Smith&lang=en
```

| Parameter | Wirkung |
|---|---|
| `firstName`, `lastName`, `name` | Name des Kunden. |
| `email` | E-Mail-Adresse, schreibgeschützt angezeigt. |
| `phone`, `company`, `reference`, `message` | Weitere Angaben des Kunden. |
| `lang`, `theme` | Erzwingt die Sprache (`pl`/`en`) oder das Design (`light`/`dark`). |
| `date`, `month`, `tz` | Anfangstag, -monat oder Zeitzone. |
| Name eines eigenen Feldes | Füllt dieses Feld vor. |

### Links aus dem CRM

In einer E-Mail-Vorlage für einen beliebigen Datensatz (zum Beispiel eine Verkaufschance) erzeugt `{{bookingLink 'contact' type='consultation'}}` einen persönlichen Buchungslink. Die darüber vorgenommene Buchung wird automatisch mit diesem Datensatz verknüpft.

## :material-web: Ihre eigene Domain { #your-own-domain }

Statt `https://crm.example.com/api/v1/Booking/contact` können Sie eine Adresse wie `https://book.example.com/contact` verwenden:

1. Setzen Sie `publicBaseUrl` auf `https://book.example.com` in den [Einstellungen](settings.md).
2. Konfigurieren Sie Ihren Webserver oder Proxy so, dass die Domain an `https://crm.example.com/api/v1/Booking/` weitergeleitet wird. Zum Beispiel in nginx:

    ```nginx
    location / {
        proxy_pass https://crm.example.com/api/v1/Booking/;
        proxy_set_header Host crm.example.com;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
    ```

3. Setzen Sie `ipHeader` und `trustedProxies`, damit die tatsächliche IP-Adresse des Kunden erkannt wird – siehe [Einstellungen](settings.md#client-ip-behind-a-proxy).

Alle von der Erweiterung erzeugten Links verwenden dann Ihre Domain.

## :material-swap-horizontal: Umstieg von Cal.com

Bestehende Cal.com-Links funktionieren weiter. Ein Link wie `https://book.example.com/team/sales/initial` öffnet das Formular mit dem Code `sales` und den Buchungstyp mit dem Code `initial`. Unterstützt werden die Parameter `name`, `email`, `notes`, `month`, `date` und `duration`.

1. Legen Sie Formulare und Buchungstypen mit den Codes aus Ihren alten Links an.
2. Leiten Sie die alte Buchungsdomain wie unter [Ihre eigene Domain](#your-own-domain) beschrieben auf EspoCRM um.
3. Ersetzen Sie die Cal.com-Einbettungscodes durch den obigen Code.
