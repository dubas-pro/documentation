---
title: Dubas QuickBooks-Integration für EspoCRM
description: Synchronisieren Sie Rechnungen, Bestellungen, Kunden, Zahlungen, Projekte und Mitarbeiter zwischen EspoCRM und QuickBooks Online.
authors:
    - dubas s.c.
---

# Dubas QuickBooks-Integration für EspoCRM

!!! tip "Kauf, Preis und Demo"
    [QuickBooks Online Integration auf devcrm.it](https://devcrm.it/product/quickbooks/?ref=docs) · Erfordert EspoCRM 8.0.0+, Sales Pack

## :material-information-outline: Allgemeine Informationen

Die QuickBooks-Integration verbindet EspoCRM mit **QuickBooks Online**. Sie hält Rechnungen, Bestellungen, Kunden, Zahlungen, Projekte, Mitarbeiter und Lieferanten zwischen Ihrem CRM und Ihrer Buchhaltung konsistent. Sie erfassen Daten nur an einer Stelle und vermeiden Duplikate sowie manuelles Übertragen.

Eine vollständige Übersicht aller Möglichkeiten finden Sie unter [Funktionen](features.md).

## :material-playlist-check: Voraussetzungen

- EspoCRM **8.0.0** oder höher.
- PHP **8.1 – 8.4**.
- Installierte Erweiterung **Sales Pack** (Rechnungen, Bestellungen, Lieferanten, Produkte).
- Ein Unternehmen in **QuickBooks Online**. QuickBooks Desktop wird nicht unterstützt.
- Eine im [Intuit Developer Portal](https://developer.intuit.com/app/developer/myapps) erstellte App. Sie wird für die API-Schlüssel und die Webhooks benötigt.
- EspoCRM ist über **HTTPS** aus dem Internet erreichbar, damit QuickBooks Webhooks zustellen kann.
- Eingerichteter und laufender EspoCRM-Cron. Die Synchronisierung läuft in Hintergrundjobs.

## :material-view-grid-plus: Installation

1. Melden Sie sich als Administrator in EspoCRM an.
2. Gehen Sie zu **Administration > Erweiterungen**.
3. Laden Sie das von dubas s.c. bereitgestellte Paket hoch und klicken Sie auf **Installieren**.
4. Leeren Sie nach der Installation den Cache und führen Sie einen Rebuild durch (**Administration > Cache leeren**, **Administration > Rebuild**).

## :material-rocket-launch-outline: Schnellstart

1. [Verbinden Sie EspoCRM mit QuickBooks](authorization.md).
2. [Richten Sie die Webhooks ein](webhooks.md), damit Änderungen aus QuickBooks automatisch in EspoCRM ankommen.
3. [Passen Sie die Synchronisierungseinstellungen an](configuration.md).
4. Optional: [Registrieren Sie QuickBooks-Projekte](projects.md).

## :material-sync: Was wird synchronisiert

| Bereich | QuickBooks → EspoCRM | EspoCRM → QuickBooks |
|---|---|---|
| [Rechnungen](invoices.md) | Erstellen, Aktualisieren, Zahlungsstatus, Stornieren, Löschen, PDF | Erstellen, Stornieren, Löschen (optional) |
| [Bestellungen](purchase-orders.md) | Erstellen, Aktualisieren, Löschen, Status „versendet“ | Erstellen bei Freigabe |
| [Kunden](customers.md) | Erstellen, Aktualisieren, Löschen, Saldo | Erstellen (optional) |
| [Zahlungen](payments.md) | Erstellen, Aktualisieren, Löschen | — |
| [Projekte](projects.md) | Zugehörige Rechnungen und Zahlungen | — |
| [Mitarbeiter & Lieferanten](users.md) | Erstellen, Aktualisieren, Deaktivieren | Erstellen, Deaktivieren |

## :material-alert-circle-outline: Einschränkungen

- Es wird ausschließlich **QuickBooks Online** unterstützt.
- Projekte können nicht über die QuickBooks-API erstellt werden. Sie müssen manuell registriert werden, siehe [Projekte](projects.md).
- Produkte werden nicht als eigener Katalog synchronisiert. Sie werden nur beim Import von Rechnungspositionen zugeordnet oder angelegt.

## :material-lifebuoy: Support

Wenn etwas nicht wie erwartet funktioniert, lesen Sie zuerst die [Fehlerbehebung](troubleshooting.md). Sie erreichen uns unter **contact@dubas.pro**.

!!! tip "Kauf, Preis und Demo"
    [QuickBooks Online Integration auf devcrm.it](https://devcrm.it/product/quickbooks/?ref=docs) · Erfordert EspoCRM 8.0.0+, Sales Pack
