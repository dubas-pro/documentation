---
title: Formulare – Dubas Chat
description: Formulare vor dem Chat sowie Chat-Formulare, die Agenten oder der KI-Assistent während einer Unterhaltung senden.
authors:
    - dubas s.c.
---

# Formulare

Dubas Chat kennt zwei Arten von Formularen: das am Widget definierte **Formular vor dem Chat** (Pre-chat form) und **Chat-Formulare**, die Agenten (oder der KI-Assistent) während einer Unterhaltung senden können.

## :material-form-select: Formular vor dem Chat { #pre-chat-form }

Legen Sie am Widget das Feld **Pre-chat form fields (JSON)** fest. Lassen Sie es leer, um das Standardformular zu verwenden: Vorname, Nachname und E-Mail.

```json
[
  {"name": "firstName", "type": "text", "label": "@fieldFirstName", "required": true, "half": true},
  {"name": "lastName", "type": "text", "label": "@fieldLastName", "half": true},
  {"name": "email", "type": "email", "label": "@fieldEmail", "required": true},
  {"name": "category", "type": "select", "label": "Topic", "options": ["sales", "support"]},
  {"name": "message", "type": "textarea", "label": "How can we help?"}
]
```

| Eigenschaft | Beschreibung |
|---|---|
| `name` | Feldname. `firstName`, `lastName`, `email`, `phone`, `category` und `message` werden erkannt und an der Unterhaltung gespeichert. |
| `type` | `text`, `email`, `tel`, `select`, `textarea`, `checkbox`. |
| `label` | Text oder ein Übersetzungsschlüssel, der mit `@` beginnt. |
| `required` | Das Feld muss ausgefüllt werden. |
| `half` | Zwei Felder mit `half` werden in einer Zeile angezeigt. |

Übersetzen Sie die Bezeichnungen pro Sprache unter **Texts in other languages → Field labels (JSON)**.

## :material-form-textbox: Chat-Formulare

*Chat Forms* werden während einer Unterhaltung gesendet, zum Beispiel um für einen Rückruf eine Telefonnummer zu erfragen.

| Feld | Beschreibung |
|---|---|
| Internal name | Eindeutiger Name, den Agenten und der KI-Assistent verwenden. |
| Title for customer, Message to customer | Werden im Widget über dem Formular angezeigt. |
| Fields (JSON) | Gleiches Format wie beim Formular vor dem Chat, zusätzlich die Typen `number` und `date` sowie die optionale Eigenschaft `mapTo`. |
| Button text | Beschriftung der Senden-Schaltfläche. |
| Save to Contact/Lead | Werte von Feldern mit `mapTo` (zum Beispiel `phoneNumber`, `title`, `website`, `addressCity`, `accountName` bei Leads) werden in **leere** Felder des mit der Unterhaltung verknüpften Kontakts oder Leads geschrieben. |
| Identify customer in CRM | Nach dem Absenden wird der Kunde anhand der E-Mail-Adresse gesucht (zuerst Kontakt, dann Lead). Existiert keiner, wird ein neuer Lead angelegt und verknüpft. Bestehende Datensätze werden nur vorgeschlagen, bis die Identität verifiziert ist. Das Formular muss ein E-Mail-Feld enthalten. |
| Available to the AI assistant | Der KI-Assistent darf dieses Formular anbieten. Siehe unten. |

Der Kunde kann ein Formular ausfüllen oder ablehnen. In einer Unterhaltung kann jeweils nur ein Formular geöffnet sein. Übermittelte Werte werden an der Unterhaltung gespeichert und den Agenten angezeigt.

### Vom KI-Assistenten angebotene Formulare

Der KI-Assistent sieht nur Formulare, die **aktiv** sind und bei denen **Available to the AI assistant** aktiviert ist. Das CRM prüft diese Kennzeichnung erneut, wenn der Assistent das Öffnen eines Formulars anfordert. Aktivieren Sie sie nur für Formulare, die gefahrlos ohne Agenten angezeigt werden können, etwa eine Rückrufanfrage. Formulare, die in CRM-Datensätze schreiben (*Save to Contact/Lead*, *Identify customer in CRM*), sollten Sie besser den Agenten überlassen.
