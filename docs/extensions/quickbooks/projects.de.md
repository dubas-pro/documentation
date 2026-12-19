---
title: Projekte – QuickBooks-Integration
description: QuickBooks-Projekte mit ihren Rechnungen und Zahlungen in EspoCRM verfolgen.
authors:
    - dubas s.c.
---

# QuickBooks-Projekte

Ein **Projekt** in EspoCRM bündelt alles, was zu einem QuickBooks-Projekt gehört: Rechnungen, Zahlungen und den Kunden.

!!! info
    QuickBooks erlaubt es nicht, Projekte über die API zu erstellen. Projekte müssen daher in QuickBooks angelegt und anschließend in EspoCRM registriert werden.

## :material-plus-circle-outline: Projekt registrieren

1. Legen Sie das Projekt in QuickBooks an.
2. Öffnen Sie es und kopieren Sie die ID aus der Adressleiste:

    ```
    https://qbo.intuit.com/app/projects/projectdetails?id=XXXXXXXXX
    ```

    `XXXXXXXXX` ist die Projekt-ID.

3. Öffnen Sie in EspoCRM **Projects** und klicken Sie auf **Create Project**.
4. Geben Sie die **Project Id** ein und speichern Sie.

Nach kurzer Zeit, zwischen einigen Sekunden und einigen Minuten, führt EspoCRM Folgendes aus:

- ermittelt den Kunden des Projekts und verknüpft den **Account**,
- importiert und verknüpft die **Rechnungen** des Projekts,
- importiert und verknüpft die **Zahlungen** des Projekts.

Neue Rechnungen, die in QuickBooks für das Projekt erstellt werden, werden automatisch damit verknüpft. Eine Rechnung, die ein Projekt, aber keinen Account hat, erhält den Account des Projekts.

## :material-refresh: Aktualisieren

Verwenden Sie **Fetch Project details from QuickBooks** im Menü der Projektdetailansicht, um jederzeit die neuesten Daten zu laden.
