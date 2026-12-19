---
title: Fehlerbehebung – QuickBooks-Integration
description: Häufige Probleme mit der QuickBooks-Integration und ihre Lösungen.
authors:
    - dubas s.c.
---

# Fehlerbehebung

## :material-sync-alert: Änderungen aus QuickBooks erscheinen nicht in EspoCRM

1. Prüfen Sie, ob der Cron läuft (**Administration > Geplante Jobs**, die Zeiten der letzten Ausführung sind aktuell).
2. Öffnen Sie **Administration > QuickBooks Webhooks**:
    - **überhaupt keine Ereignisse**: Prüfen Sie die Endpoint-URL im Intuit Developer Portal und stellen Sie sicher, dass EspoCRM über HTTPS aus dem Internet erreichbar ist,
    - Ereignisse mit Status **Failed**: Öffnen Sie das Ereignis, um die Fehlermeldung zu sehen,
    - Ereignisse, die im Status **Created** hängen: Die Job-Warteschlange läuft nicht.
3. Stellen Sie sicher, dass das **Webhook Verifier Token** in EspoCRM mit dem im Intuit Developer Portal übereinstimmt. Ein falsches Token führt dazu, dass Webhooks abgelehnt werden.
4. Verwenden Sie die manuelle Aktion **Fetch from QuickBooks** am Datensatz.

## :material-numeric: Die Rechnungsnummer in EspoCRM beginnt mit `QB-`

Die Rechnung hatte beim Import noch keine Nummer in QuickBooks. EspoCRM ruft sie nach einigen Minuten automatisch erneut ab. Sie können auch **Fetch invoice from QuickBooks** verwenden.

## :material-lock-alert-outline: „Not connected“ oder Autorisierungsfehler

Die Autorisierung ist möglicherweise abgelaufen oder wurde widerrufen. Verbinden Sie sich erneut unter **Externe Konten > QuickBooks**. Stellen Sie sicher, dass die **Environment** zu den verwendeten Schlüsseln passt (Development oder Production).

## :material-cart-remove: Eine Bestellung kann nicht freigegeben werden

Jede Position muss ein Produkt haben, das mit einem QuickBooks-Artikel verknüpft ist, und die Bestellung muss einen Lieferanten haben. Die Fehlermeldung nennt das fehlende Element.

## :material-package-variant-remove: Rechnungspositionen haben keine Produkte

Setzen Sie **How to manage products from QuickBooks** auf *Create new products* oder legen Sie die Produkte vor dem Import in EspoCRM an. Siehe [Konfiguration](configuration.md).

## :material-lifebuoy: Weiterhin Probleme?

Kontaktieren Sie uns unter **contact@dubas.pro**. Geben Sie die EspoCRM-Version, die Version der Erweiterung und, falls vorhanden, die Fehlermeldung aus dem Webhook-Protokoll an.
