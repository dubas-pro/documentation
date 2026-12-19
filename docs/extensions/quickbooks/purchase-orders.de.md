---
title: Bestellungen – QuickBooks-Integration
description: Synchronisierung von Bestellungen zwischen EspoCRM Sales Pack und QuickBooks Online.
authors:
    - dubas s.c.
---

# Bestellungen

Bestellungen (Purchase Orders) aus dem Sales Pack werden in beide Richtungen synchronisiert.

## :material-download: QuickBooks → EspoCRM

- In QuickBooks erstellte oder geänderte Bestellungen werden mit Nummer, Daten, Beträgen und Positionen importiert.
- Der Lieferant (Vendor) wird einem **Supplier** zugeordnet. Ein fehlender Lieferant wird automatisch angelegt.
- Wird eine Bestellung aus QuickBooks per E-Mail versendet, wechselt ihr Status von *Draft* zu *Released*.
- In QuickBooks gelöschte Bestellungen werden aus EspoCRM entfernt.

## :material-upload: EspoCRM → QuickBooks

Eine Bestellung wird an QuickBooks übertragen, sobald sie in EspoCRM den Status **Released** erhält. Stellen Sie vor der Freigabe sicher, dass:

- die Bestellung einen **Supplier** hat. Existiert der Lieferant in QuickBooks noch nicht, wird er als Vendor angelegt,
- jede Position ein **Produkt** hat, das mit einem QuickBooks-Artikel (Item) verknüpft ist.

Ist eine Voraussetzung nicht erfüllt, zeigt das Speichern eine eindeutige Fehlermeldung an und es wird nichts an QuickBooks gesendet.

!!! note "Hinweis"
    Das Löschen einer Bestellung in EspoCRM löscht sie nicht in QuickBooks.

## :material-gesture-tap-button: Manuelle Aktionen

- **Fetch purchase order from QuickBooks** im Menü der Detailansicht.
- **Fetch selected Purchase Orders**, eine Massenaktion in der Listenansicht.
