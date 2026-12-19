---
title: Verbindung mit QuickBooks
description: So erstellen Sie QuickBooks-API-Schlüssel und autorisieren EspoCRM für den Zugriff auf Ihr QuickBooks-Online-Unternehmen.
authors:
    - dubas s.c.
---

# Verbindung mit QuickBooks

Die Verbindung wird in drei Schritten eingerichtet. Zuerst erstellen Sie eine App im Intuit Developer Portal. Anschließend trägt ein Administrator deren API-Schlüssel in EspoCRM ein. Zum Schluss autorisiert ein Benutzer den Zugriff auf das QuickBooks-Unternehmen.

## :material-key-outline: Schritt 1 – App im Intuit Developer Portal erstellen

1. Melden Sie sich im [Intuit Developer Portal](https://developer.intuit.com/app/developer/myapps) an.
2. Klicken Sie auf **Create an app** und wählen Sie **QuickBooks Online and Payments**.
3. Geben Sie den Namen der App ein und wählen Sie den Bereich **Accounting**.
4. Öffnen Sie **Keys and credentials** für die gewünschte Umgebung (**Development** für eine Sandbox, **Production** für ein Live-Unternehmen).
5. Fügen Sie die Redirect-URI Ihres EspoCRM hinzu:

    ```
    https://your-crm.example.com/oauth-callback.php
    ```

6. Kopieren Sie die **Client ID** und das **Client Secret**.

!!! warning "Produktionsschlüssel"
    Intuit verlangt das Ausfüllen des App-Bewertungsfragebogens (app assessment questionnaire), bevor Produktionsschlüssel ausgestellt werden.

## :material-cog-outline: Schritt 2 – Schlüssel in EspoCRM eintragen

1. Gehen Sie zu **Administration > Integrationen > QuickBooks**.
2. Aktivieren Sie die Integration.
3. Fügen Sie **Client ID** und **Client Secret** ein.
4. Wählen Sie die **Environment**. Sie muss der Umgebung entsprechen, aus der die Schlüssel stammen.
5. Fügen Sie das **Webhook Verifier Token** ein. Siehe [Webhooks](webhooks.md).
6. Speichern Sie.

## :material-account-key-outline: Schritt 3 – Zugriff autorisieren

1. Klicken Sie auf Ihr Benutzermenü und öffnen Sie **Externe Konten**.
2. Wählen Sie **QuickBooks**, aktivieren Sie es und klicken Sie auf **Verbinden**.
3. Melden Sie sich bei Intuit an und wählen Sie das QuickBooks-Unternehmen, das Sie verbinden möchten.
4. Prüfen Sie nach der Rückkehr zu EspoCRM, dass das Unternehmen ausgewählt ist (**Realm ID**). Der Name des verbundenen Unternehmens wird in EspoCRM angezeigt.

Das Zugriffstoken wird automatisch aktualisiert. Wenn die Autorisierung in QuickBooks widerrufen wird oder abläuft, wiederholen Sie Schritt 3.

!!! tip "Tipp"
    Verwenden Sie für die QuickBooks-Verbindung einen eigenen technischen Benutzer oder einen Administrator. So hängt die Hintergrundsynchronisierung nicht vom Konto eines einzelnen Mitarbeiters ab.
