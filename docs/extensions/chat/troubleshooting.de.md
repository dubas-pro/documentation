---
title: Fehlerbehebung – Dubas Chat
description: Häufige Probleme mit Dubas Chat und ihre Lösungen.
authors:
    - dubas s.c.
---

# Fehlerbehebung

## :material-eye-off-outline: Das Widget erscheint nicht auf meiner Website

- Tragen Sie die Domain der Website am Widget unter **Allowed domains** ein. Eine leere Liste blockiert die Einbettung überall.
- Prüfen Sie, ob das Widget **Active** ist und **Offline mode** außerhalb der Arbeitszeiten nicht auf *Hide widget* steht.
- Öffnen Sie die Browserkonsole. Ein `frame-ancestors`-Fehler bedeutet, dass die Domain nicht erlaubt ist.

## :material-square-outline: Weißer Hintergrund um das Widget { #white-background-around-the-widget }

Browser zeichnen einen undurchsichtigen Hintergrund hinter einem iframe, wenn sich das Farbschema der Seite und des Frames unterscheiden. Aktuelle Versionen setzen ein passendes Schema – die Seite lädt also noch eine alte `loader.js`:

1. Prüfen Sie, was ausgeliefert wird: `curl -s https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js | grep -o "color-scheme:[a-z]*"` sollte `color-scheme:light` zurückgeben.
2. Wird ein anderer Wert zurückgegeben, leeren Sie `loader.js` in Ihrem CDN oder ergänzen Sie die Loader-URL im Einbettungscode um `?v=<number>`.

## :material-update: Änderungen sind nach einer Aktualisierung nicht sichtbar

- Führen Sie **Rebuild** und **Cache leeren** aus und laden Sie den Browser anschließend hart neu.
- Starten Sie PHP-FPM neu, um den OPcache zu leeren (Docker: `docker compose restart <app-service>`).
- Leeren Sie `loader.js` in Ihrem CDN (siehe [Einbettung](embedding.md#caching-and-cdn)).

## :material-speedometer-slow: Das gesamte CRM ist langsam geworden

Long Polling belegt PHP-Worker. Prüfen Sie `pm.max_children` Ihres PHP-FPM-Pools und setzen Sie entweder `dubasChatLongPoll` auf `0` oder vergrößern Sie den Pool. Siehe [Konfiguration](configuration.md#real-time-updates-and-performance).

## :material-account-question-outline: Besucher werden in der Konsole nicht angezeigt

- Aktivieren Sie **Track visitors** am Widget und laden Sie die Seite mit dem Widget neu.
- Stellen Sie sicher, dass Sie Agent des Widgets sind.
- Liegt das CRM hinter einem Proxy, konfigurieren Sie [vertrauenswürdige Proxys](configuration.md#trusted-proxies). Andernfalls teilen sich alle Besucher eine IP-Adresse und erreichen schnell die Ratenbegrenzung.

## :material-timer-off-outline: „Your chat session has expired“

Die Sitzung des Besuchers wurde widerrufen oder die Unterhaltung geschlossen. Der Besucher kann eine neue Unterhaltung starten. Tritt die Meldung bei jedem Chat sofort auf, prüfen Sie, ob das CRM auf dem aktuellen Stand ist und `siteUrl` mit der im Browser verwendeten Adresse übereinstimmt.

## :material-robot-confused-outline: Der KI-Assistent antwortet nicht

- Prüfen Sie das Ausführungsprotokoll in n8n. Eine abgelehnte Signatur bedeutet in der Regel, dass das Secret in n8n vom **HMAC secret** am Widget abweicht, der n8n-Node „Webhook“ den unveränderten Body (Raw Body) nicht bereitstellt oder die Uhren der beiden Server um mehr als 5 Minuten voneinander abweichen.
- Das CRM wartet 25 Sekunden. Verwenden Sie für langsame Workflows den [asynchronen Callback](ai-assistant.md#asynchronous-replies).
- n8n in einem privaten Netzwerk erfordert `dubasChatAllowPrivateWebhooks`.
- Suchen Sie in `data/logs` nach Einträgen `DubasChat n8n`.

## :material-hook-off: Mein Hook wird nicht ausgeführt

- Führen Sie nach dem Hinzufügen eines Hooks **Cache leeren** aus; EspoCRM speichert die Hook-Liste im Cache.
- Prüfen Sie, ob Namespace und Klassenname zum Dateipfad passen und ob keine andere Hook-Klasse für `ChatConversation` denselben kurzen Klassennamen hat.
- Suchen Sie in `data/logs` nach Einträgen `DubasChat event`. Ausnahmen in Hooks werden abgefangen und dort protokolliert.
- Beachten Sie, dass Protokollmeldungen der Stufe `info` mit der Standard-Protokollstufe nicht geschrieben werden.
- Prüfen Sie die Felder `lifecycleEvent` und `lifecycleEventAt` der Unterhaltung, um zu sehen, welches Ereignis zuletzt erfasst wurde.

## :material-alert-outline: „Content Security Policy … worker-src 'none'“ in der Browserkonsole

Diese Report-only-Richtlinie wird weder von EspoCRM noch von Dubas Chat gesendet; sie stammt meist von einer Proxy- oder CDN-Regel. Sie blockiert nichts. Um die Warnung zu entfernen, erlauben Sie `worker-src 'self'` in dieser Richtlinie.

## :material-bell-off-outline: Push-Benachrichtigungen kommen nicht an

- Aktivieren Sie sie über die Glocken-Schaltfläche in der Konsole und erlauben Sie Benachrichtigungen im Browser.
- Push erfordert HTTPS und einen Browser, der Service Worker unterstützt.
