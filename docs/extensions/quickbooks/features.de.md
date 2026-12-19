---
title: Funktionen – QuickBooks-Integration
description: Vollständige Funktionsübersicht der Dubas QuickBooks-Integration für EspoCRM.
authors:
    - dubas s.c.
---

# Funktionen

Die Erweiterung verbindet EspoCRM mit **QuickBooks Online** (API v3, OAuth 2.0). Sie arbeitet mit der Erweiterung **Sales Pack** zusammen, die Rechnungen, Bestellungen und Lieferanten bereitstellt.

## :material-connection: Verbindung und Konfiguration

- **OAuth-2.0-Verbindung** zu QuickBooks (**Administration > Integrationen > QuickBooks**) mit automatischer Token-Aktualisierung.
- **Auswahl des QuickBooks-Unternehmens (Realm ID)**. Der Name des verbundenen Unternehmens wird in EspoCRM angezeigt.
- **Webhook Verifier Token** zur Prüfung der Signatur eingehender Webhooks.
- **QuickBooks-Einstellungen** (**Administration > QuickBooks Settings**):
    - Kundensynchronisierung zu QuickBooks (ein/aus),
    - Anlegen eines Accounts in EspoCRM, wenn eine Rechnung aus QuickBooks auf einen unbekannten Kunden verweist,
    - Löschen von Rechnungen in QuickBooks, wenn sie in EspoCRM gelöscht werden,
    - Standardwährung,
    - Anlegen neuer Produkte aus QuickBooks-Rechnungspositionen (oder nicht).
- **Zugriffsrechte:** eigener QuickBooks-Bereich in den Rollen.

Siehe [Verbindung mit QuickBooks](authorization.md) und [Konfiguration](configuration.md).

## :material-webhook: Synchronisierung QuickBooks → EspoCRM (Webhooks)

- **Empfang und Prüfung:** Ereignisse aus QuickBooks werden in Echtzeit empfangen und anhand ihrer Signatur geprüft.
- **Verarbeitung im Hintergrund:**
    - Ereignisse werden in eine Warteschlange gestellt und im Hintergrund verarbeitet,
    - eine Verzögerung von etwa einer Minute fasst mehrere Änderungen desselben Datensatzes zusammen,
    - Status: Created → Processing → Success / Skipped / Failed, mit Fehlermeldung,
    - jedes Ereignis wird mit dem zugehörigen EspoCRM-Datensatz verknüpft.

| QuickBooks-Entität | EspoCRM-Entität | Operationen |
|---|---|---|
| Invoice | Rechnung (Sales Pack) | Create, Update, Delete, Void, Emailed |
| PurchaseOrder | Bestellung (Sales Pack) | Create, Update, Delete, Emailed |
| Customer | Account | Create, Update, Delete |
| Payment | Zahlung + Zahlungspositionen | Create, Update, Delete |
| Employee | Benutzer | Create, Update, Delete (Trennung) |
| Vendor | Benutzer | Create, Update, Delete (Trennung) |

Siehe [Webhooks](webhooks.md).

## :material-file-document-outline: Rechnungen

- **Import aus QuickBooks:**
    - Nummer (vorläufig `QB-<id>`, bis QuickBooks eine Nummer vergibt),
    - Daten, Beträge, Saldo, Bestellnummer des Kunden, Link zur Online-Rechnung, Account und Projekt,
    - Positionen, die Produkten zugeordnet werden (optional automatisch angelegt),
    - die Rechnungs-PDF als Anhang,
    - Rechnungen ohne Nummer werden nach einigen Minuten erneut abgerufen.
- **Statuszuordnung:**
    - storniert (void) → Canceled,
    - bezahlt → Paid,
    - per E-Mail versendet → Sent,
    - sonst → Draft,
    - Canceled und Rejected werden nie überschrieben.
- **EspoCRM → QuickBooks:**
    - Erstellen einer Rechnung (Adressen, Fälligkeitsdatum, Beschreibung, Positionen); ein fehlender Kunde wird automatisch angelegt,
    - Stornieren in EspoCRM → Void in QuickBooks,
    - Löschen in EspoCRM → Löschen in QuickBooks (optional).
- **Manuelle Aktionen:** Abruf einer einzelnen Rechnung und Massenaktion für ausgewählte Rechnungen.
- **Automatische Account-Zuordnung** anhand des Projekts.
- **Geplanter Job** zur Aktualisierung offener Rechnungen.

Siehe [Rechnungen](invoices.md).

## :material-cart-outline: Bestellungen

- **Import aus QuickBooks:** Nummer, Positionen, Lieferant (wird in EspoCRM angelegt, falls nicht vorhanden).
- **Status:** Versand per E-Mail in QuickBooks → Released.
- **EspoCRM → QuickBooks:** Die Bestellung wird bei Freigabe (Released) angelegt; ein fehlender Lieferant wird automatisch erstellt.
- **Manuelle Aktionen:** Einzel- und Massenabruf.

Siehe [Bestellungen](purchase-orders.md).

## :material-account-group-outline: Kunden

- **Import und Aktualisierung aus QuickBooks:** Name, Saldo mit Währung, E-Mail, Telefon, Rechnungsadresse.
- **Übertragung neuer Accounts an QuickBooks** (optional).
- **Aktualisierung des Kundensaldos** nach Änderungen an Rechnungen und Zahlungen.
- **Zahlungen und Projekte** sind am Account sichtbar.

Siehe [Kunden](customers.md).

## :material-cash-multiple: Zahlungen

- **Zahlungen, Zahlungspositionen und Zahlungsmethoden** aus QuickBooks.
- **Verknüpfungen:** Zahlungen werden mit Rechnungen, Accounts und Projekten verbunden.

Siehe [Zahlungen](payments.md).

## :material-briefcase-outline: QuickBooks-Projekte

- **Registrierung eines Projekts** in EspoCRM anhand seiner QuickBooks-ID.
- **Automatische Verknüpfung** von Account, Rechnungen und Zahlungen des Projekts.
- **Manuelle Aktion:** Aktualisierung der Projektdaten.

Siehe [Projekte](projects.md).

## :material-account-tie-outline: Benutzer: Mitarbeiter und Lieferanten

- **Übertragung an QuickBooks:** Ein als Employee oder Vendor markierter Benutzer wird in QuickBooks angelegt.
- **Zuordnung per E-Mail** beim Import aus QuickBooks.
- **Löschen eines Benutzers in EspoCRM** deaktiviert den Mitarbeiter in QuickBooks.
- **Löschen in QuickBooks** trennt den Benutzer in EspoCRM lediglich.
- **Manuelle Aktion:** Verknüpfung eines Benutzers mit einem Mitarbeiter in QuickBooks.

Siehe [Mitarbeiter & Lieferanten](users.md).

## :material-tools: Werkzeuge

- **Konsolenbefehle** zum Abrufen und Anzeigen eines Datensatzes aus QuickBooks.
- **Webhook-Protokoll** im Administrationsbereich.
- **Schutz vor Synchronisierungsschleifen:** Änderungen aus QuickBooks werden nicht zurückgesendet.

## :material-alert-circle-outline: Einschränkungen

- **Bestellungen:** Das Löschen einer Bestellung in EspoCRM löscht sie nicht in QuickBooks.
- **Produkte:** werden nicht als eigener Katalog synchronisiert.
- **Projekte:** können nicht über die QuickBooks-API erstellt werden.
- **Geplanter Job:** Der Job zur Rechnungsaktualisierung muss manuell unter Geplante Jobs angelegt werden.
