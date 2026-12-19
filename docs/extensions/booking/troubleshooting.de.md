---
title: Sicherheit und Fehlerbehebung – Dubas Booking
description: Empfohlene Sicherheitskonfiguration und Lösungen für häufige Probleme mit Dubas Booking.
authors:
    - dubas s.c.
---

# Sicherheit und Fehlerbehebung

## :material-shield-lock-outline: Sicherheit

Buchungsseiten sind öffentlich, deshalb ist die Erweiterung defensiv aufgebaut: Öffentliche Seiten geben niemals CRM-Daten preis, jede Übermittlung wird auf dem Server validiert, Bots werden durch Captcha und Ratenbegrenzungen gestoppt, Doppelbuchungen sind ausgeschlossen, und jeder Kundenlink ist signiert und gewährt Zugriff auf genau eine Buchung.

Empfohlene Konfiguration:

- [ ] Tragen Sie Ihre Domains unter *Domains allowed to embed the form* ein.
- [ ] Lassen Sie Benutzer nur ihre eigenen **Calendar Sources** sehen – sie enthalten geheime Kalenderlinks.
- [ ] Schränken Sie das Feld **Booking details** (IP-Adresse, Browser) mit der Sicherheit auf Feldebene ein und erwähnen Sie diese Daten in Ihrer Datenschutzerklärung.
- [ ] Setzen Sie hinter einem Proxy `ipHeader` und `trustedProxies` – siehe [Einstellungen](settings.md#client-ip-behind-a-proxy).
- [ ] Verwenden Sie für stark frequentierte öffentliche Formulare Cloudflare Turnstile.
- [ ] Halten Sie das Jwt-Secret geheim.

Bitte melden Sie Sicherheitsprobleme vertraulich [über unser Formular](https://dubas.pro/form/contact).

## :material-calendar-blank-outline: Keine freien Termine

Öffnen Sie **Availability diagnostics** im Menü des Buchungstyps und prüfen Sie:

1. **Benutzer** – der Typ hat *Available users*, und diese sind aktiv.
2. **Arbeitszeiten** – die Benutzer haben einen Arbeitszeitkalender, der diesen Tag abdeckt.
3. **Booking hours** des Typs – keine `off`-Regel für diesen Tag.
4. **Minimum notice** und **Earliest start** – nicht zu weit in der Zukunft.
5. **Book ahead (days)** – nicht zu klein.
6. **All attend** – eine ständig belegte Person blendet alle Termine aus.

## :material-calendar-alert: Belegte Zeiten werden ignoriert { #busy-times-are-ignored }

1. Führen Sie **Availability diagnostics** für diesen Tag aus. Oft ist ein anderer Benutzer frei und übernimmt den Termin (*One at random*).
2. Öffnen Sie die Kalenderquelle, klicken Sie auf **Sync now** und prüfen Sie *Last error*.
3. Funktioniert es nur nach **Sync now**, läuft der EspoCRM-Cron nicht.
4. Der Link muss die **geheime / veröffentlichte ICS**-Adresse des Kalenders sein.
5. Als *Frei* markierte und abgesagte Ereignisse blockieren keine Termine.

## :material-speedometer: „Too Many Attempts“

Eine Ratenbegrenzung wurde erreicht. Fügen Sie Ihre IP während der Tests zu `rateLimitWhitelist` hinzu. Konfigurieren Sie hinter einem Proxy `ipHeader` und `trustedProxies`.

## :material-timer-off-outline: „The Form Has Expired“

Die Seite war länger als 6 Stunden geöffnet, oder das Formular wurde bereits abgesendet. Ein Neuladen der Seite behebt das Problem.

## :material-eye-off-outline: Das Formular wird auf meiner Website nicht angezeigt

- Ihre Domain ist nicht unter *Domains allowed to embed the form* eingetragen.
- Ihr Webserver oder Proxy sendet für die Buchungsseiten einen `X-Frame-Options`-Header.

## :material-link-off: Der Link in der E-Mail ist abgelaufen

Die Buchung hat den Status *Held* oder *Not Held*, der Link ist älter als `manageLinkDays`, oder das Jwt-Secret wurde geändert.

## :material-paperclip-off: Keine Einladung an der E-Mail

Die E-Mail muss einen Buchungslink aus einem Helper enthalten (oder die Buchung als Parent haben), an den Kunden oder einen Gast gesendet werden und von einem Benutzer stammen, der die Buchung sehen kann.

## :material-eye-outline: Neue Felder sind nicht sichtbar

Fügen Sie sie im **Layout-Manager** hinzu. Führen Sie nach einer Installation oder einem Update **Cache leeren** und **Rebuild** aus.

## :material-lifebuoy: Weiterhin Probleme?

[Kontaktieren Sie uns](https://dubas.pro/form/contact) und geben Sie die EspoCRM-Version, die Version der Erweiterung und eine Beschreibung des Problems an.
