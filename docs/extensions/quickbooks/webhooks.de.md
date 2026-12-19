---
title: Webhooks – QuickBooks-Integration
description: Änderungen aus QuickBooks Online in Echtzeit in EspoCRM empfangen.
authors:
    - dubas s.c.
---

# Webhooks

Mit Webhooks benachrichtigt QuickBooks EspoCRM über Änderungen, sobald sie stattfinden. Ohne Webhooks gelangen Änderungen aus QuickBooks nur über die manuellen Aktionen und den geplanten Job in EspoCRM.

## :material-webhook: Einrichtung

1. Öffnen Sie im [Intuit Developer Portal](https://developer.intuit.com/app/developer/myapps) Ihre App und gehen Sie für die gewählte Umgebung zu **Webhooks**.
2. Geben Sie die Endpoint-URL ein:

    ```
    https://your-crm.example.com/api/v1/QuickBooks/webhook
    ```

3. Wählen Sie die Ereignisse **Customer**, **Employee**, **Vendor**, **Invoice**, **Payment** und **PurchaseOrder** für alle Operationen.
4. Speichern Sie und kopieren Sie anschließend das **Verifier Token**.
5. Gehen Sie in EspoCRM zu **Administration > Integrationen > QuickBooks**, fügen Sie das Token in **Webhook Verifier Token** ein und speichern Sie.

!!! danger "Setzen Sie immer das Verifier Token"
    Ist das Token gesetzt, akzeptiert EspoCRM nur von QuickBooks signierte Webhooks und lehnt alle anderen Anfragen ab. Ohne Token werden Webhooks ungeprüft angenommen und es wird eine Warnung ins Log geschrieben.

## :material-format-list-checks: Unterstützte Ereignisse

| QuickBooks-Entität | Operationen |
|---|---|
| Invoice | Create, Update, Delete, Void, Emailed |
| Purchase Order | Create, Update, Delete, Emailed |
| Customer | Create, Update, Delete |
| Payment | Create, Update, Delete |
| Employee | Create, Update, Delete |
| Vendor | Create, Update, Delete |

Andere Ereignisse werden empfangen, protokolliert und als *Skipped* markiert.

## :material-timer-sand: Verarbeitung

- Ereignisse werden im Hintergrund von der EspoCRM-Job-Warteschlange verarbeitet, daher muss der Cron laufen.
- Create- und Update-Ereignisse werden mit einer kurzen Verzögerung von etwa einer Minute verarbeitet. Mehrere Benachrichtigungen zum selben Datensatz werden zu einer zusammengefasst. So importiert EspoCRM die endgültige Version eines Dokuments und keine Zwischenstände, während es in QuickBooks noch bearbeitet wird.
- Jeder Import übernimmt immer den vollständigen, aktuellen Stand des Datensatzes aus QuickBooks.

## :material-clipboard-list-outline: Webhook-Protokoll

Alle empfangenen Webhooks können unter **Administration > QuickBooks Webhooks** eingesehen werden. Jedes Ereignis hat einen Status:

| Status | Bedeutung |
|---|---|
| **Created** | Empfangen und wartet in der Warteschlange. |
| **Processing** | Wird verarbeitet. |
| **Success** | Erfolgreich verarbeitet. |
| **Skipped** | Nicht unterstützt oder mit einem anderen Ereignis zum selben Datensatz zusammengefasst. |
| **Failed** | Verarbeitung fehlgeschlagen. Die Fehlermeldung ist am Ereignis gespeichert. |

Jedes Ereignis wird mit dem zugehörigen EspoCRM-Datensatz verknüpft, sofern dieser gefunden werden kann.
