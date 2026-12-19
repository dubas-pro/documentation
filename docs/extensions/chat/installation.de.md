---
title: Installation – Dubas Chat
description: Installation, Aktualisierung und Deinstallation von Dubas Chat sowie Zugriff für Agenten.
authors:
    - dubas s.c.
---

# Installation

## :material-package-variant-closed: Paket installieren

1. Gehen Sie zu **Administration → Erweiterungen**.
2. Laden Sie das Paket `dubas-chat-x.y.z.zip` hoch und klicken Sie auf **Installieren**.
3. Gehen Sie zu **Administration → Rebuild** und anschließend zu **Administration → Cache leeren**.
4. Laden Sie den Browser mit einem harten Neuladen neu (Strg+Umschalt+R).

Das Installationsprogramm legt den geplanten Job **DubasChat: close stale conversations** an, der alle 5 Minuten läuft. Stellen Sie sicher, dass der EspoCRM-Cron läuft – andernfalls werden verwaiste Chats nie geschlossen und die Datenaufbewahrungsregeln nicht angewendet.

!!! warning "Manuelles Ersetzen von Dateien"
    Wenn Sie durch Kopieren von Dateien aktualisieren, statt das Paket zu installieren, läuft das Installationsprogramm nicht. Legen Sie den geplanten Job dann selbst unter **Administration → Geplante Jobs** an: Job `DubasChatCloseStale`, Zeitplan `*/5 * * * *`.

## :material-account-key-outline: Zugriff für Agenten { #give-agents-access }

Der Zugriff auf die Chat Console wird über den Bereich **Chat Console** in den Rollen gesteuert.

1. Öffnen Sie **Administration → Rollen** und bearbeiten Sie die Rolle Ihrer Agenten.
2. Aktivieren Sie den Bereich **Chat Console**.
3. Fügen Sie jeden Agenten im Panel **Agents** jedes Widgets hinzu, das er betreuen soll. Administratoren sehen alle Widgets.

!!! tip "Datensatzzugriff einschränken"
    Agenten benötigen keinen Rollenzugriff auf die Entitäten *Chat Conversation*, *Chat Message*, *Chat Participant* oder *Chat Visitor*. Die Konsole prüft den Zugriff selbst anhand der Widget-Zugehörigkeit. Wenn Sie diesen Entitäten in einer Rolle den Zugriff „all“ gewähren, können Benutzer über die REST-API jede Unterhaltung lesen. Belassen Sie den Zugriff daher auf „no“, sofern Sie keine Berichte benötigen.

## :material-server-network: Hinter einem Reverse Proxy

Läuft EspoCRM hinter einem Reverse Proxy, in einem Container-Netzwerk oder hinter Cloudflare, konfigurieren Sie vertrauenswürdige Proxys, damit der Chat die echte IP-Adresse des Besuchers sieht. Siehe [Konfiguration](configuration.md#trusted-proxies).

## :material-update: Aktualisierung

1. Installieren Sie das neue Paket über das alte.
2. Führen Sie **Rebuild** und **Cache leeren** aus.
3. Wenn Sie PHP-FPM mit OPcache betreiben, starten Sie PHP-FPM neu (bei Docker: `docker compose restart <app-service>`).
4. Liegt Ihre Website hinter einem CDN, leeren Sie die zwischengespeicherte `loader.js` oder ändern Sie ihren Parameter `?v=` im Einbettungscode. Siehe [Einbettung](embedding.md#caching-and-cdn).

Die Widget-Skripte `widget.js` und `widget.css` werden automatisch versioniert und müssen nicht aus dem Cache entfernt werden.

## :material-delete-outline: Deinstallation

Bei der Deinstallation werden der geplante Job und das Verzeichnis `data/cache/dubas-chat` entfernt. Einstellungen in `data/config.php` (zum Beispiel die Schlüssel für Push-Benachrichtigungen) bleiben erhalten, damit bestehende Push-Abonnements nach einer Neuinstallation weiter funktionieren.
