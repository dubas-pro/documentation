---
title: Rechnungen – QuickBooks-Integration
description: Rechnungssynchronisierung zwischen EspoCRM Sales Pack und QuickBooks Online.
authors:
    - dubas s.c.
---

# Rechnungen

Rechnungen aus dem Sales Pack werden in beide Richtungen synchronisiert.

## :material-download: QuickBooks → EspoCRM

Wird eine Rechnung in QuickBooks erstellt oder geändert, importiert EspoCRM:

- **Nummer** und **Name**: die Rechnungsnummer aus QuickBooks,
- Daten, Beträge und den **Rechnungssaldo**,
- die **Bestellnummer** des Kunden,
- **QuickBooks Invoice Link**, die Online-Version der Rechnung,
- den zugehörigen **Account** und das **Projekt**,
- **Positionen**, die vorhandenen Produkten zugeordnet oder je nach [Konfiguration](configuration.md) neu angelegt werden,
- **Invoice File**, die PDF-Version der Rechnung.

!!! info "Rechnungen ohne Nummer"
    QuickBooks kann eine Rechnung senden, bevor sie eine Nummer hat. In diesem Fall verwendet EspoCRM die vorläufige Nummer `QB-<id>` und ruft die Rechnung einige Minuten später erneut ab, um die endgültige Nummer zu übernehmen.

### Statuszuordnung

| Situation in QuickBooks | Status in EspoCRM |
|---|---|
| Rechnung storniert (void) | Canceled |
| Rechnung vollständig bezahlt (Saldo 0) | Paid |
| Rechnung per E-Mail an den Kunden gesendet | Sent |
| Sonst | Draft |

Rechnungen mit dem Status *Canceled* oder *Rejected* in EspoCRM behalten ihren Status.

## :material-upload: EspoCRM → QuickBooks

- Eine neu in EspoCRM erstellte Rechnung wird mit Kunde, Adressen, Fälligkeitsdatum, Beschreibung und Positionen in QuickBooks angelegt. Existiert der Kunde in QuickBooks noch nicht, wird er zuerst erstellt.
- Produkte werden mit QuickBooks-Artikeln (Items) verknüpft, wenn dem Produkt ein QuickBooks-Artikel zugewiesen ist.
- Das Stornieren einer Rechnung in EspoCRM setzt sie in QuickBooks auf **Void**.
- Das Löschen einer Rechnung in EspoCRM löscht sie in QuickBooks, jedoch nur, wenn **Enable records removal in QuickBooks** aktiviert ist.

## :material-gesture-tap-button: Manuelle Aktionen

- **Fetch invoice from QuickBooks** im Menü der Rechnungsdetailansicht aktualisiert eine einzelne Rechnung.
- **Fetch selected Invoices**, eine Massenaktion in der Listenansicht, aktualisiert mehrere Rechnungen gleichzeitig.

Verwenden Sie diese Aktionen, wenn Sie sofort die neuesten Daten benötigen oder ein Webhook verloren gegangen ist.

## :material-account-cash-outline: Zahlungen

In QuickBooks auf die Rechnung angewendete Zahlungen werden im Panel **Payment Items** der Rechnung angezeigt. Siehe [Zahlungen](payments.md).
