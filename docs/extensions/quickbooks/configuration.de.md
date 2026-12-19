---
title: Konfiguration – QuickBooks-Integration
description: Synchronisierungseinstellungen, geplanter Job und Zugriffsrechte der QuickBooks-Integration.
authors:
    - dubas s.c.
---

# Konfiguration

## :material-tune: Synchronisierungseinstellungen

Die Synchronisierungseinstellungen finden Sie unter **Administration > QuickBooks Settings**.

| Einstellung | Beschreibung |
|---|---|
| **Enable Customers Sync** | Neue Accounts, die in EspoCRM angelegt werden, werden automatisch als Kunden (Customers) in QuickBooks erstellt. |
| **Create customer if not exist** | Verweist eine aus QuickBooks importierte Rechnung auf einen Kunden, der in EspoCRM nicht existiert, wird ein neuer Account angelegt. Ist die Option deaktiviert, wird die Rechnung ohne Account importiert. |
| **Enable records removal in QuickBooks** | Das Löschen einer Rechnung in EspoCRM löscht sie auch in QuickBooks. Standardmäßig deaktiviert, damit das Löschen im CRM niemals Buchhaltungsdaten entfernt. |
| **Currency** | Standardwährung, die verwendet wird, wenn QuickBooks keine Währung liefert. |
| **How to manage products from QuickBooks** | *Don't create new products*: Rechnungspositionen werden nur mit vorhandenen Produkten verknüpft. *Create new products*: Fehlende Produkte werden in EspoCRM angelegt. |

## :material-clock-outline: Geplanter Job

Die Integration stellt den Job **Schedule Invoice Fetching** bereit. Er aktualisiert regelmäßig noch offene Rechnungen, also Rechnungen, die nicht den Status *Paid*, *Canceled* oder *Rejected* haben. Er dient als Absicherung, falls ein Webhook verloren gegangen ist.

Der Job wird nicht automatisch angelegt. So aktivieren Sie ihn:

1. Gehen Sie zu **Administration > Geplante Jobs** und klicken Sie auf **Geplanten Job erstellen**.
2. Wählen Sie **Schedule Invoice Fetching**.
3. Legen Sie den Zeitplan fest, zum Beispiel einmal täglich: `0 3 * * *`.
4. Setzen Sie den Status auf **Aktiv** und speichern Sie.

## :material-shield-account-outline: Zugriffsrechte

Die Integration fügt den Rollen den Bereich **QuickBooks** hinzu. Nur Benutzer mit Zugriff auf diesen Bereich können das externe QuickBooks-Konto und die manuellen Aktionen „Fetch from QuickBooks“ verwenden.
