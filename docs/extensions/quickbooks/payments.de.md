---
title: Zahlungen – QuickBooks-Integration
description: Import von QuickBooks-Zahlungen in EspoCRM.
authors:
    - dubas s.c.
---

# Zahlungen

Zahlungen werden in QuickBooks erfasst und in EspoCRM importiert. In EspoCRM sind sie schreibgeschützt, sodass QuickBooks die maßgebliche Quelle für die Buchhaltung bleibt.

## :material-cash-multiple: Datenmodell

- **Payment (Zahlung)**: eine vom Kunden erhaltene Zahlung mit Betrag, Datum, Zahlungsmethode, Account und Projekt.
- **Payment Item (Zahlungsposition)**: der Teil einer Zahlung, der einer bestimmten Rechnung zugeordnet ist. Eine Zahlung kann mehrere Rechnungen abdecken.
- **Payment Method (Zahlungsmethode)**: die in QuickBooks definierten Zahlungsmethoden.

## :material-sync: Funktionsweise

- In QuickBooks erstellte, geänderte und gelöschte Zahlungen werden in EspoCRM übernommen.
- Zahlungspositionen werden mit den passenden Rechnungen verknüpft. Saldo und Status der Rechnung werden aktualisiert, sodass eine vollständig bezahlte Rechnung den Status *Paid* erhält.
- Der Kundensaldo wird nach jeder Änderung aktualisiert.

Zahlungen sind in den Detailansichten von **Account**, **Rechnung** und **Projekt** sichtbar.
