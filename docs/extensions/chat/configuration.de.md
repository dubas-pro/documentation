---
title: Konfiguration – Dubas Chat
description: Serverweite Konfigurationsschlüssel, vertrauenswürdige Proxys und Einstellungen für Echtzeit-Aktualisierungen in Dubas Chat.
authors:
    - dubas s.c.
---

# Konfiguration

Die meisten Einstellungen befinden sich am Widget. Serverweite Einstellungen sind Schlüssel in `data/config.php` (oder `data/config-internal.php`). Mit *system* oder *admin* gekennzeichnete Schlüssel werden nie an die Browser von Benutzern ohne Administratorrechte gesendet.

## :material-key-variant: Schlüssel

| Schlüssel | Standard | Beschreibung |
|---|---|---|
| `dubasChatPublicUrl` | `siteUrl` | Basis-URL für Widget und API, wenn der Chat von einer eigenen Domain ausgeliefert wird (zum Beispiel `https://chat.example.com`). |
| `dubasChatTrustedProxies` | `[]` | IP-Adressen oder CIDR-Bereiche von Reverse Proxys, deren Header `X-Forwarded-For` / `CF-Connecting-IP` vertrauenswürdig sind. Siehe unten. |
| `dubasChatRateLimitFactor` | `1.0` | Multipliziert alle öffentlichen Ratenbegrenzungen. Mit `2` werden sie verdoppelt. |
| `dubasChatUploadQuotaMb` | `50` | Tägliches Upload-Kontingent pro Besucher in MB. |
| `dubasChatClamd` | leer | Adresse des ClamAV-Daemons, zum Beispiel `unix:///run/clamav/clamd.ctl` oder `tcp://clamav:3310`. Leer deaktiviert den Scan. |
| `dubasChatClamdFailClosed` | `false` | Mit `true` werden Uploads abgelehnt, wenn ClamAV nicht erreichbar ist. |
| `dubasChatAllowPrivateWebhooks` | `false` | Erlaubt, dass der n8n-Webhook auf eine private IP-Adresse zeigt (für n8n im selben internen Netzwerk). |
| `dubasChatGeoUrl` | leer | URL-Vorlage für die IP-Geolokalisierung; `{ip}` wird durch die IP des Besuchers ersetzt. Leer deaktiviert die Abfragen. Hinter Cloudflare wird das Land ohne Abfrage aus den Cloudflare-Headern übernommen. |
| `dubasChatRetentionDays` | `180` | Nach dieser Anzahl von Tagen werden IP-Adressen und User Agents geschlossener Unterhaltungen anonymisiert. |
| `dubasChatLongPoll` | `0` | Long-Polling-Dauer in Sekunden für die Agenten-Konsole (0–25). `0` verwendet Short Polling. |
| `dubasChatLongPollVisitor` | wie oben | Long-Polling-Dauer für Besucher. |
| `dubasChatLongPollMax` | `20` | Maximale Anzahl gleichzeitiger Long-Poll-Anfragen von Besuchern. |
| `dubasChatLongPollPerConversation` | `2` | Maximale Anzahl von Long-Poll-Anfragen pro Unterhaltung. |
| `dubasChatTeamEditMinutes` | `15` | Wie lange Team-Chat-Nachrichten bearbeitet werden können (1–1440). |
| `dubasChatTeamUploadMb` | `10` | Maximale Dateigröße im Team-Chat (bis 50). |
| `dubasChatVapidSubject` | ausgehende E-Mail-Adresse | Kontaktangabe für Push-Dienste, `mailto:…` oder `https://…`. Die Push-Schlüssel werden automatisch erzeugt. |

## :material-shield-check-outline: Vertrauenswürdige Proxys { #trusted-proxies }

Ratenbegrenzung, Sperren und Besucher-Tracking basieren auf der IP-Adresse des Besuchers. Läuft EspoCRM hinter einem Reverse Proxy, in einem Container-Netzwerk oder hinter Cloudflare, sieht PHP stattdessen die Adresse des Proxys. Tragen Sie die Proxy-Netzwerke ein, damit die echte Adresse aus den weitergeleiteten Headern gelesen wird. Tragen Sie sie in `dubasChatTrustedProxies` ein, z. B. `172.16.0.0/12`, `10.0.0.0/8` und `192.168.0.0/16`.

!!! danger "Direkten Zugriff unterbinden"
    Weitergeleitete Header kann jeder fälschen, der Ihren Server unter Umgehung des Proxys erreicht. Stellen Sie sicher, dass der Webserver nur Datenverkehr vom Proxy annimmt: Binden Sie veröffentlichte Ports an `127.0.0.1`, verwenden Sie eine Firewall, die nur Ihren Proxy zulässt (bei Cloudflare: dessen IP-Bereiche), oder nutzen Sie einen Tunnel.

## :material-speedometer: Echtzeit-Aktualisierungen und Leistung { #real-time-updates-and-performance }

Ohne WebSocket fragen Konsole und Widget den Server regelmäßig ab (Polling).

- **Short Polling (Standard).** Die Konsole prüft jede Sekunde mit einer sehr leichtgewichtigen Anfrage auf Änderungen und lädt Daten nur, wenn sich etwas geändert hat. Ausgeblendete Tabs prüfen alle 10 Sekunden.
- **Long Polling.** Jede wartende Anfrage belegt für ihre gesamte Dauer einen PHP-Worker. Aktivieren Sie es nur, wenn Ihr PHP-FPM-Pool groß genug ist, zum Beispiel `pm.max_children = 20` mit `dubasChatLongPoll = 10` und `dubasChatLongPollMax = 6`.

!!! warning "Kleine PHP-FPM-Pools"
    Viele PHP-FPM-Images verwenden standardmäßig `pm.max_children = 5`. Ist Long Polling auf einem solchen Pool aktiviert, können wenige offene Konsolen und Chats alle Worker belegen und das gesamte CRM verlangsamen.
