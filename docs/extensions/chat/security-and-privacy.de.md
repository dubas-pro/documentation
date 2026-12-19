---
title: Sicherheit und Datenschutz – Dubas Chat
description: Wie Dubas Chat Ihr CRM schützt, welche Aufgaben bei Ihnen liegen und welche Einstellungen die DSGVO betreffen.
authors:
    - dubas s.c.
---

# Sicherheit und Datenschutz

## :material-shield-lock-outline: Wie der Chat Ihr CRM schützt

| Bereich | Schutz |
|---|---|
| Öffentliche API | Jede Anfrage aus dem Widget durchläuft eine Prüfung: erlaubter Host und Origin, Ratenbegrenzung pro IP und pro Besucher, Sperren, Upload-Kontingent und eine Mindestausfülldauer für Formulare. |
| Einbettung in Frames | Die Widget-Seite sendet eine Content Security Policy mit Nonce und eine aus **Allowed domains** erzeugte `frame-ancestors`-Direktive. Eine leere Liste bedeutet, dass das Widget nirgends eingebettet werden kann. |
| Eingaben von Besuchern | Namen, Betreffzeilen und URLs werden bereinigt, und jeder Wert wird bei der Anzeige maskiert. Sensible Query-Parameter werden aus Seiten-URLs entfernt. |
| Identität | Eingegebene E-Mail-Adressen sind nicht vertrauenswürdig. Bestehende CRM-Datensätze werden nur vorgeschlagen, bis die Identität verifiziert ist; Verlauf und Links zu Datensätzen sind nur bei verifizierten oder neu angelegten Datensätzen verfügbar. |
| Sitzungen | Besuchersitzungen sind an das Gerät gebunden und werden nach dem Schließen der Unterhaltung widerrufen. |
| Verifizierungscodes | 6 Ziffern, als HMAC gespeichert, 10 Minuten gültig, 5 Versuche. |
| Unterhaltungscodes | Nur einmal verwendbar, mit Fehlversuchslimits pro IP und pro Widget. |
| Dateien | Positivliste erlaubter Dateitypen (kein SVG, HTML oder Office-Makros), optionaler ClamAV-Scan, signierte Download-Links mit etwa 2 Stunden Gültigkeit, Auslieferung als Anhang mit Sandbox-Richtlinie. Verwaiste Uploads werden entfernt. |
| KI-Assistent | Anfragen werden mit HMAC und Zeitstempel signiert; Callbacks werden geprüft und Wiederholungen abgelehnt. Webhook-URLs müssen HTTPS verwenden, dürfen nicht auf private Adressen zeigen (sofern nicht erlaubt), Weiterleitungen werden nicht verfolgt und Antworten sind auf 1 MB begrenzt. |
| Agenten-API | Bei jedem Zugriff auf eine Unterhaltung wird geprüft, ob der Agent zum Widget gehört. Ändernde Aktionen erfordern POST. |
| Secrets | Das HMAC-Secret und das Identitäts-Secret sind nur für Administratoren sichtbar. |
| Push-Benachrichtigungen | Ohne SDKs von Drittanbietern umgesetzt: VAPID-Authentifizierung mit dem privaten Schlüssel in der internen Konfiguration, Verschlüsselung der Inhalte nach RFC 8291 und nur bekannte Push-Dienste (Google, Mozilla, Microsoft, Apple) als Endpunkte zugelassen. |

## :material-clipboard-check-outline: Ihre Aufgaben

- Tragen Sie unter **Allowed domains** nur Ihre eigenen Domains ein.
- Konfigurieren Sie [vertrauenswürdige Proxys](configuration.md#trusted-proxies) und blockieren Sie den direkten Zugriff auf den Server.
- Belassen Sie den Rollenzugriff von Agenten auf Chat-Entitäten auf „no“ (siehe [Installation](installation.md#give-agents-access)).
- Wählen Sie unter **KB categories** nur Kategorien aus, die öffentlich sein sollen.
- Protokollieren oder speichern Sie Verifizierungscodes niemals in Ihren eigenen Hooks.

## :material-incognito: Datenschutz (DSGVO)

- **Einwilligung.** Lassen Sie **Require GDPR consent** aktiviert und verlinken Sie im Einwilligungstext Ihre Datenschutzerklärung.
- **Besucher-Tracking** (Anwesenheit auf der Website) erfordert nach EU-Recht eine Einwilligung. Aktivieren Sie **Track visitors** erst, nachdem der Besucher dies in Ihrem Cookie-Banner akzeptiert hat.
- **Typing preview** (Tippvorschau) lässt Agenten noch nicht gesendeten Text sehen. Weisen Sie in Ihrer Datenschutzerklärung darauf hin oder deaktivieren Sie die Funktion.
- **Geolokalisierung** sendet IP-Adressen von Besuchern nur dann an einen externen Dienst, wenn `dubasChatGeoUrl` gesetzt ist.
- **Aufbewahrung.** IP-Adressen und User Agents werden nach `dubasChatRetentionDays` Tagen (Standard 180) anonymisiert. Anwesenheitsdaten von Besuchern werden nach 30 Tagen entfernt. Dies erfolgt im geplanten Job, daher muss der Cron aktiv sein.
- **KI-Assistent.** Nachrichten von Besuchern werden an Ihre n8n-Instanz und von dort an den von Ihnen konfigurierten Modellanbieter gesendet. Berücksichtigen Sie dies in Ihrer Datenschutzerklärung und in Ihren Auftragsverarbeitungsverträgen.
