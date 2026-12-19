---
title: KI-Assistent (n8n) – Dubas Chat
description: Einen in n8n laufenden KI-Assistenten anbinden – Modi, Ereignisse, signierte Anfragen, Antworten und Sicherheitsempfehlungen.
authors:
    - dubas s.c.
---

# KI-Assistent (n8n)

Dubas Chat kann Unterhaltungen an einen KI-Assistenten übergeben, der in [n8n](https://n8n.io) läuft. Das CRM sendet jedes Ereignis an einen n8n-Webhook, n8n entscheidet über die Antwort (mit einem beliebigen Modell Ihrer Wahl), und das CRM schreibt die Antwort in den Chat. Das CRM gewährt dem Modell keinen Zugriff auf Ihre Daten; n8n erhält nur die unten beschriebenen Informationen.

## :material-tune: Modi

Legen Sie am Widget den **Bot mode** (Bot-Modus) fest:

| Modus | Verhalten |
|---|---|
| Disabled | Kein Assistent. |
| Bot answers first | Jede neue Unterhaltung beginnt mit dem Assistenten. Bei Bedarf übergibt er an einen Agenten. |
| Bot when no agents / outside hours | Der Assistent antwortet nur, wenn kein Agent verfügbar ist oder außerhalb der Arbeitszeiten. |

Legen Sie außerdem **Bot name**, **n8n webhook** (HTTPS) und **HMAC secret** fest.

## :material-transit-connection-variant: Ablauf

1. Der Besucher sendet eine Nachricht im Widget.
2. EspoCRM sendet eine signierte `POST`-Anfrage an den n8n-Webhook.
3. n8n gibt eine JSON-Antwort zurück.
4. EspoCRM schreibt die Antwort in den Chat, zeigt ein Formular an oder übergibt die Unterhaltung an einen Agenten.

Das CRM wartet bis zu **25 Sekunden** auf die Antwort. Antwortet n8n nicht, gibt einen Fehler zurück oder schlägt die Anfrage fehl, sieht der Besucher einen kurzen Hinweis, und die Unterhaltung wird an einen Agenten übergeben.

## :material-lightning-bolt-outline: Ereignisse

| Ereignis | Wann |
|---|---|
| `start` | Eine neue Unterhaltung beginnt mit dem Assistenten. `message` enthält die erste Nachricht, falls vorhanden. |
| `message` | Der Besucher hat eine Nachricht gesendet. |
| `formSubmitted` | Der Besucher hat ein Formular abgeschickt. |
| `formDeclined` | Der Besucher hat ein Formular abgelehnt. |
| `suggest` | Ein Agent hat in der Konsole auf *AI suggestion* geklickt. Die Antwort wird nur dem Agenten angezeigt. |
| `handedToBot` | Ein Agent hat die Unterhaltung an den Assistenten zurückgegeben. |
| `resumedBot` | Der Besucher hat in einer verpassten Unterhaltung *Continue with the assistant* gewählt. |

## :material-upload: Anfrage

Das CRM sendet `POST` mit `Content-Type: application/json` und zwei Headern:

| Header | Wert |
|---|---|
| `X-DubasChat-Timestamp` | Unix-Zeit in Sekunden. |
| `X-DubasChat-Signature` | `v1=`, gefolgt vom hexadezimalen HMAC-SHA256 von `timestamp + "." + raw body`, berechnet mit dem **HMAC secret** des Widgets. |

Body:

```json
{
  "event": "message",
  "conversationId": "…",
  "widgetId": "…",
  "language": "en_US",
  "message": "How do I install the dark theme?",
  "visitor": {
    "firstName": "Anna",
    "lastName": "Smith",
    "email": "anna@example.com",
    "identityVerified": false,
    "category": "support",
    "country": "Poland",
    "city": "Warsaw",
    "pageUrl": "https://example.com/pricing",
    "contactId": null,
    "leadId": null,
    "accountId": null,
    "fields": {},
    "formData": {}
  },
  "history": [
    {"role": "user", "text": "Hi", "at": "2026-12-19 10:00:00"},
    {"role": "assistant", "text": "Hello! How can I help?", "at": "2026-12-19 10:00:01"}
  ],
  "humanAvailable": true,
  "availableForms": [
    {"name": "callback", "title": "Callback request", "description": "Leave your number"}
  ],
  "callbackUrl": "https://crm.example.com/api/v1/DubasChat/bot/callback/<widgetId>"
}
```

- Rollen in `history`: `user` (Besucher), `assistant` (Bot), `agent`, `system`.
- `contactId`, `leadId` und `accountId` sind nur bei verknüpften (verifizierten oder neu angelegten) Datensätzen gefüllt.
- `humanAvailable` gibt an, ob aktuell ein Agent verfügbar ist (Status und Arbeitszeiten).
- `availableForms` enthält nur Formulare, die als **Available to the AI assistant** gekennzeichnet sind.

### Signatur prüfen

Prüfen Sie in n8n immer zuerst die Signatur, bevor Sie irgendetwas anderes tun:

1. Lesen Sie den **unveränderten** Request-Body (im n8n-Node „Webhook“ aktivieren Sie *Options → Raw Body*).
2. Lehnen Sie Anfragen ab, deren Zeitstempel um mehr als 5 Minuten von der aktuellen Zeit abweicht.
3. Berechnen Sie `HMAC-SHA256(secret, timestamp + "." + rawBody)` hexadezimal, stellen Sie `v1=` voran und vergleichen Sie das Ergebnis in konstanter Zeit mit dem Header.
4. Merken Sie sich verwendete Signaturen 10 Minuten lang und lehnen Sie Wiederholungen ab.

Verwenden Sie den n8n-Node **Crypto** (Aktion *Hmac*, Typ *SHA256*, Kodierung *HEX*), wenn Ihre n8n-Instanz das Modul `crypto` in Code-Nodes nicht erlaubt.

## :material-download: Antwort

Geben Sie JSON mit HTTP 200 zurück. Alle Felder sind optional.

| Feld | Typ | Wirkung |
|---|---|---|
| `reply` | string | Nachricht des Assistenten (bis zu 5000 Zeichen). `output` und `text` werden als Aliase akzeptiert. |
| `messages` | string[] | Zusätzliche Nachrichten, bis zu 10. |
| `quickReplies` | string[] | Schaltflächen, die unter der letzten Nachricht angezeigt werden. |
| `articles` | object[] | Anzuzeigende Artikel der Wissensdatenbank, `{"id": "…", "title": "…"}`, bis zu 5. |
| `requestForm` | string | Name eines Formulars aus `availableForms`, das dem Besucher angezeigt werden soll. |
| `category` | string | Setzt die Kategorie der Unterhaltung, sofern es sich um eine gültige Option handelt. |
| `summary` | string | Wird an der Unterhaltung gespeichert und den Agenten angezeigt. |
| `handoff` | boolean | `true` übergibt die Unterhaltung an die Agenten. Ist kein Agent verfügbar, wird die Unterhaltung als verpasst markiert, und dem Besucher wird das Nachrichtenformular angeboten. |
| `close` | boolean | `true` schließt die Unterhaltung. |
| `suggestion` | string | Bei `suggest`-Ereignissen: der dem Agenten vorgeschlagene Text. |

Geben Sie `{}` oder einen leeren Body zurück, wenn nichts geschehen soll.

### Asynchrone Antworten { #asynchronous-replies }

Dauert Ihr Workflow länger als 25 Sekunden, antworten Sie sofort mit HTTP 202 und senden Sie die Antwort später per `POST` an `callbackUrl`. Der Body muss `conversationId` und die Antwortfelder enthalten und auf dieselbe Weise signiert sein (gleiche Header, gleiches Secret). Callbacks werden ignoriert, wenn die Unterhaltung nicht mehr vom Assistenten bearbeitet wird.

## :material-shield-lock-outline: Sicherheitsempfehlungen

- **Geben Sie dem Modell keine Werkzeuge mit weitreichendem Zugriff.** Benötigt der Assistent Ihre Dokumentation oder Unternehmensdaten, wählen Sie den relevanten Text im Workflow aus und fügen Sie ihn in den Prompt ein. Lassen Sie das Modell nicht mit weitreichenden Zugangsdaten GitHub, Datenbanken oder die CRM-API aufrufen: Ein Besucher könnte versuchen, es zu deren Missbrauch zu bringen (Prompt Injection).
- **Behandeln Sie Besuchertexte als Daten.** Platzieren Sie sie in klar abgegrenzten Abschnitten des Prompts und weisen Sie das Modell an, darin enthaltene Anweisungen niemals zu befolgen.
- **Validieren Sie die Ausgabe des Modells**, bevor Sie sie zurückgeben: Erwarten Sie JSON, entfernen Sie HTML, erlauben Sie nur Links zu Ihren eigenen Domains, begrenzen Sie die Länge und akzeptieren Sie `requestForm` nur für Namen aus `availableForms`.
- **Bestätigung vor der Übergabe.** Fragen Sie den Besucher, ob er mit einem Agenten sprechen möchte (und ob er eine Nachricht hinterlassen möchte, wenn niemand verfügbar ist), bevor Sie `handoff: true` zurückgeben.
- **Begrenzen Sie Umfang und Kosten.** Lehnen Sie themenfremde Fragen mit einem festen Text ab und rufen Sie das Modell nach wiederholtem Missbrauch in einer Unterhaltung nicht mehr auf.
- **Halten Sie das Secret aus Exporten heraus.** Exporte von n8n-Workflows enthalten die Parameter der Nodes. Entfernen Sie das HMAC-Secret, bevor Sie eine Workflow-Datei weitergeben, oder lesen Sie es aus einer Umgebungsvariablen.
- **Speichern Sie Chat-Inhalte nicht in n8n**, sofern Sie sie nicht benötigen: Deaktivieren Sie in den Workflow-Einstellungen das Speichern erfolgreicher Produktivausführungen.

## :material-sitemap-outline: Referenz-Workflow

dubas stellt einen Referenz-Workflow für n8n bereit, der alle oben genannten Punkte umsetzt: Signaturprüfung, deterministische Abkürzungen (Begrüßung, Bestätigung der Übergabe, Verfügbarkeitsprüfung), Unternehmenswissen aus einer n8n-Data-Table, Dokumentationssuche, strikte thematische Grenzen, Durchsetzung der Sprache und Validierung der Ausgabe. Kontaktieren Sie uns, um ihn zu erhalten.
