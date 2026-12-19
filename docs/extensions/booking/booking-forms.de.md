---
title: Buchungsformulare – Dubas Booking
description: Legen Sie fest, wie Buchungstypen dargestellt werden – Texte, Felder, Erscheinungsbild, Einwilligung und Einbettung.
authors:
    - dubas s.c.
---

# Buchungsformulare

Ein Buchungsformular steuert, *wie* Buchungstypen den Kunden präsentiert werden. Sie legen Formulare unter **Booking Forms** an. Der Datensatz hat vier Tabs.

## :material-cog-outline: Allgemein

| Feld | Beschreibung |
|---|---|
| Name, Code | Der Code ist Teil des Links, z. B. `…/Booking/contact`. |
| Active | Ein inaktives Formular ist nicht verfügbar. |
| Title, Intro text, Message after booking | Texte, die auf der Buchungsseite angezeigt werden. |
| Booking types | Vom Formular angebotene Typen. Leer = alle öffentlichen Typen. |
| Users | Schränkt optional ein, welche Benutzer Buchungen aus diesem Formular erhalten können. |

## :material-form-textbox: Formularfelder

| Feld | Beschreibung |
|---|---|
| Visible fields | Telefon, Firma, Referenznummer, „What is it about“, Kontaktweg, Gäste, zusätzliche Informationen. Name und E-Mail werden immer angezeigt. |
| Required fields | Welche der sichtbaren Felder Pflichtfelder sind. |
| Confirm email | Der Kunde gibt die Adresse zweimal ein. Standardmäßig aktiviert. |
| Custom fields (JSON) | Ihre eigenen Felder, siehe unten. |

### Eigene Felder

Fügen Sie eigene Felder als JSON hinzu. Die Antworten werden in der Beschreibung der Buchung gespeichert und können zusätzlich in ein Feld der Buchung oder eines neu angelegten Leads übernommen werden:

```json
[
  {"name": "taxId", "label": {"en_US": "Tax ID", "pl_PL": "NIP"}, "type": "varchar", "saveTo": "Lead.cTaxId"},
  {"name": "size", "label": "Company size", "type": "enum", "required": true, "options": ["1-10", "11-50", "51+"]}
]
```

Verfügbare Typen: `varchar`, `text`, `enum`, `bool`, `int`, `url`. Bestehende Kontakte und Leads werden nie überschrieben.

## :material-palette-outline: Erscheinungsbild

| Feld | Beschreibung |
|---|---|
| Accent color | Hauptfarbe der Seite und der Schaltflächen in E-Mails. |
| Default language | Automatisch (Polnisch für polnische Browser, sonst Englisch), Polnisch oder Englisch. |
| Time format | Automatisch, 24h oder 12h. |
| Colors – light / dark theme | Optionale Farben für jedes Design. Leere Felder verwenden die Standardwerte. |

## :material-shield-check-outline: Einwilligung und Sicherheit { #consent-and-security }

| Feld | Beschreibung |
|---|---|
| Terms link, Privacy policy link | Überschreiben die globalen Links für dieses Formular. |
| Consent in the form | Immer, nur wenn Links gesetzt sind, oder nie. |
| Captcha | Integrierte unsichtbare Prüfung (Standard), Cloudflare Turnstile, hCaptcha, reCAPTCHA oder keine. |
| Domains allowed to embed the form | Eine pro Zeile, z. B. `https://example.com`. **Leer = jede Website.** |
| Send emails to the client | Von der Erweiterung selbst gesendete E-Mails. In der Regel deaktiviert – siehe [E-Mails](emails.md). |

!!! warning "Tragen Sie Ihre Domains ein"
    Ist die Liste *Domains allowed to embed the form* leer, kann jede Website Ihr Formular einbetten. Tragen Sie Ihre eigenen Domains ein, um dies zu verhindern.

## :material-format-list-checks: Ein Formular, mehrere Typen

Ein Formular mit mehreren Typen zeigt eine Typauswahl an. Um es mit einem vorausgewählten Typ zu öffnen, hängen Sie den Code des Typs an den Link an: `…/Booking/contact/consultation`.
