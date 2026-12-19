---
title: Widgets – Dubas Chat
description: Chat-Widgets anlegen und konfigurieren – Routing, Arbeitszeiten, Erscheinungsbild, Texte, Sprachen und Funktionen.
authors:
    - dubas s.c.
---

# Widgets

Ein Widget ist eine Chat-Installation: ihr Erscheinungsbild, ihre Texte, Arbeitszeiten, Agenten und ihr Verhalten. Sie können mehrere Widgets anlegen, zum Beispiel eines pro Website oder pro Abteilung.

Gehen Sie zu **Chat Widgets** und klicken Sie auf **Erstellen**. Der öffentliche Schlüssel und das HMAC-Secret werden beim Speichern des Widgets erzeugt.

## :material-cog-outline: Allgemein

| Feld | Beschreibung |
|---|---|
| Name | Interner Name, der den Agenten angezeigt wird. |
| Active | Inaktive Widgets werden auf Websites und in der Konsole ausgeblendet. |
| Allowed domains | Domains, auf denen das Widget eingebettet werden darf, zum Beispiel `example.com` oder `*.example.com`. **Ist das Feld leer, kann das Widget nirgends eingebettet werden** – tragen Sie immer Ihre Website ein. |
| Embed code | Einbettungscode zum direkten Einfügen in Ihre Website. Siehe [Einbettung](embedding.md). |
| Agents | Benutzer, die Chats aus diesem Widget bearbeiten. |
| Available in portals | Portalbenutzer der ausgewählten Portale können im Tab *Messages* eine Support-Unterhaltung starten. Sie werden automatisch verifiziert und mit ihrem Kontakt und Account verknüpft. |

## :material-call-split: Routing

| Feld | Beschreibung |
|---|---|
| Routing | **Everyone sees it** – der erste Agent, der den Chat übernimmt, erhält ihn. **Round robin** – Chats werden den Agenten reihum zugewiesen. **Least busy agent** – der Agent mit den wenigsten offenen Chats. |
| Max chats per agent | Agenten mit dieser Anzahl aktiver Chats werden bei der automatischen Zuweisung übersprungen. |
| Accept timeout (s) | Nimmt innerhalb dieser Zeit niemand den Chat an, wird er als *missed* (verpasst) markiert, und dem Kunden wird das Nachrichtenformular (und, falls konfiguriert, der KI-Assistent) angeboten. |
| Auto-close after (min) | Aktive Chats ohne Aktivität werden nach dieser Zeit geschlossen. `0` deaktiviert die Funktion. |
| Close abandoned chats after (s) | Chats in der Warteschlange, beim Bot oder verpasste Chats werden geschlossen, wenn der Besucher so lange nicht mehr gesehen wurde. `0` deaktiviert die Funktion. |
| Transfer acceptance | Ob der Ziel-Agent eine Weiterleitung annehmen muss: nie, nur wenn der Agent offline ist, oder immer. |
| Transfer acceptance timeout (s) | Reagiert der Ziel-Agent nicht, bleibt der Chat beim aktuellen Agenten. |
| Save new customers as | Einen **Lead**, einen **Kontakt** oder nichts anlegen (nur bestehende Datensätze verknüpfen). |

## :material-clock-outline: Arbeitszeiten

| Feld | Beschreibung |
|---|---|
| Open 24/7 | Ignoriert den Zeitplan. |
| Time zone | Zeitzone des Zeitplans. |
| Schedule combination | Eigenen Zeitplan verwenden, einen EspoCRM-Arbeitskalender, beide (nur Zeiten, die beide erlauben) oder einen von beiden. |
| Monday … Sunday | Zeiträume wie `09:00-17:00` oder `08:00-12:00,13:00-16:00`. Leer bedeutet geschlossen. |
| Days off | Daten im Format `YYYY-MM-DD`. |

Außerhalb der Arbeitszeiten verhält sich das Widget gemäß **Offline mode** (Offline-Modus, siehe [Offline-Nachrichten und Tickets](offline-and-tickets.md)) oder übergibt die Unterhaltung an den KI-Assistenten, wenn **Bot mode** (Bot-Modus) auf *Bot when no agents / outside hours* steht.

## :material-palette-outline: Erscheinungsbild

| Feld | Beschreibung |
|---|---|
| Theme | Vordefinierte Farben oder **Custom colors**, wodurch die unten stehenden Farbfelder aktiviert werden. |
| Position | Unten rechts oder unten links. |
| Font | Systemschrift, Serifenschrift oder abgerundete Schrift. |
| Corner radius (px) | 0–30. |
| Window width (px) | Breite des Fensters, das sich aus der Chat-Blase öffnet, 300–640 px. Standard 380. |
| Window height (px) | Maximale Höhe dieses Fensters, 400–1100 px. Es ist nie höher als das Browserfenster. Standard 650. |
| Colors | Primärfarbe, Text auf Primärfarbe, Hintergrund, Text, Sprechblasen von Kunde und Agent. |

Auf Bildschirmen schmaler als 520 px öffnet sich der Chat immer im Vollbild. Besucher können die Textgröße selbst über das Widget-Menü ändern. Das Zeitformat (12 oder 24 Stunden) richtet sich nach den CRM-Einstellungen.

## :material-translate: Texte und Sprachen

| Feld | Beschreibung |
|---|---|
| Language of texts | Die Sprache, in der die Texte im Widget-Datensatz verfasst sind, zum Beispiel `en_US`. |
| Title, Subtitle | Kopfzeile des Widgets. |
| Welcome message | Erste Nachricht, die in einem neuen Chat angezeigt wird. |
| Offline message | Wird außerhalb der Arbeitszeiten angezeigt. |
| Require GDPR consent / Consent text | Fügt dem Formular vor dem Chat ein Pflicht-Kontrollkästchen für die DSGVO-Einwilligung hinzu. |

Weitere Sprachen fügen Sie im Panel **Texts in other languages** hinzu. Jeder Eintrag (*Chat Widget Locale*) hat einen Sprachcode (die Sprache muss in EspoCRM aktiviert sein), eigene Texte und optional Übersetzungen der Feldbezeichnungen im JSON-Format, zum Beispiel:

```json
{"firstName": "Vorname", "category.sales": "Vertrieb"}
```

Das Widget wählt die Browsersprache des Besuchers oder die Sprache aus dem Attribut `data-lang`. Besucher können die Sprache im Widget wechseln.

## :material-form-select: Formular vor dem Chat

**Pre-chat form fields (JSON)** legt fest, was der Besucher vor Beginn des Chats ausfüllt. Lassen Sie das Feld leer, um das Standardformular zu verwenden (Vorname, Nachname, E-Mail). Siehe [Formulare](forms.md#pre-chat-form).

## :material-star-outline: Funktionen

| Feld | Beschreibung |
|---|---|
| Allow file uploads / Allow screenshots | Besucher dürfen Dateien oder einen Screenshot der Seite anhängen. |
| Max file size (MB) | 1–50 MB pro Datei. |
| Knowledge base in widget / KB categories | Zeigt die Artikelsuche an. Siehe [Wissensdatenbank](knowledge-base.md). |
| Meeting booking link | Fügt dem Widget-Menü den Eintrag *Book a meeting* hinzu (Calendly, Microsoft Bookings, Google Calendar …). |
| Typing preview for agents | Agenten sehen, was der Besucher tippt, bevor die Nachricht gesendet wird. Weisen Sie in Ihrer Datenschutzerklärung darauf hin oder deaktivieren Sie die Funktion. |
| Track visitors | Zeigt in der Konsole die Besucher an, die sich gerade auf Ihrer Website befinden, und ermöglicht es Agenten, sie zu einem Chat einzuladen. Erfordert nach EU-Recht die Einwilligung des Besuchers. |
| Proactive invitation validity (min) | Wie lange eine von einem Agenten gesendete Einladung sichtbar bleibt. |
| Conversation code validity (h) | Wie lange Codes zum Beitreten einer Unterhaltung gültig sind. |

Nach dem Ende einer Unterhaltung können Besucher sie bewerten und einen Kommentar hinterlassen. Die Bewertung wird den Agenten in der Konsole angezeigt.

## :material-robot-outline: KI-Assistent

| Feld | Beschreibung |
|---|---|
| Bot mode | Disabled, **Bot answers first** oder **Bot when no agents / outside hours**. |
| Bot name | Name, der den Besuchern angezeigt wird. |
| n8n webhook | HTTPS-URL des n8n-Webhooks. |
| HMAC secret | 32–64 Zeichen ohne Leerzeichen, zum Signieren der Anfragen. Leer lassen, um es automatisch zu erzeugen. Nur für Administratoren sichtbar. |

Siehe [KI-Assistent (n8n)](ai-assistant.md).

## :material-card-account-details-outline: Identität

| Feld | Beschreibung |
|---|---|
| Identity verification secret | Optional. Ermöglicht es Ihrer Website, angemeldete Benutzer als verifiziert zu kennzeichnen. Siehe [Einbettung](embedding.md#logged-in-users). |

## :material-content-copy: Widget duplizieren

Beim Duplizieren eines Widgets werden der öffentliche Schlüssel und das HMAC-Secret nicht kopiert. Die Kopie erhält beim Speichern neue Werte, sodass beide Widgets eigene Schlüssel haben.
