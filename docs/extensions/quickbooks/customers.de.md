---
title: Kunden – QuickBooks-Integration
description: Synchronisierung von EspoCRM-Accounts mit QuickBooks-Kunden.
authors:
    - dubas s.c.
---

# Kunden

**Accounts** in EspoCRM entsprechen den **Kunden (Customers)** in QuickBooks.

## :material-download: QuickBooks → EspoCRM

In QuickBooks erstellte oder geänderte Kunden aktualisieren den zugehörigen Account:

- Name,
- E-Mail und Telefon,
- Rechnungsadresse,
- **QuickBooks Balance**, der offene Saldo des Kunden mit Währung.

Felder, die in QuickBooks leer sind, überschreiben keine bereits in EspoCRM erfassten Daten. Der Saldo wird außerdem bei jeder Änderung an Rechnungen oder Zahlungen des Kunden aktualisiert.

## :material-upload: EspoCRM → QuickBooks

Ist **Enable Customers Sync** aktiviert, wird ein neu in EspoCRM angelegter Account zusammen mit Rechnungsadresse, E-Mail und Telefon in QuickBooks erstellt.

Ein Kunde wird außerdem automatisch in QuickBooks angelegt, wenn Sie eine Rechnung für einen Account erstellen, der noch nicht mit QuickBooks verknüpft ist.

## :material-link-variant: Verknüpfte Datensätze

Die Detailansicht des Accounts zeigt die QuickBooks-**Zahlungen** und -**Projekte** des Kunden.
