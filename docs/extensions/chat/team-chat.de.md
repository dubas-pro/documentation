---
title: Team-Chat und Portal – Dubas Chat
description: Interner Team-Chat für Mitarbeiter sowie Nachrichten und Live-Support für Benutzer des EspoCRM-Portals.
authors:
    - dubas s.c.
---

# Team-Chat und Portalnachrichten

Neben dem Kunden-Chat enthält Dubas Chat einen internen **Team-Chat** für Mitarbeiter. Er ist im Tab **Team** der Chat Console und unter **Internal Messages** verfügbar. Optional können ihn auch Portalbenutzer verwenden.

## :material-account-group-outline: Zugriff für Mitarbeiter

Gewähren Sie in den Rollen folgende Bereiche:

| Bereich | Erlaubt |
|---|---|
| Team chat | Nutzung des Team-Chats. |
| Team chat: create threads | Anlegen neuer Gruppen-Threads. |
| Team chat: edit and delete | Bearbeiten und Löschen eigener Nachrichten innerhalb des Bearbeitungszeitraums. |
| Internal Message | Der Tab *Internal Messages*. |

Nachrichten können `dubasChatTeamEditMinutes` Minuten lang bearbeitet werden (Standard 15). Dateien bis `dubasChatTeamUploadMb` MB (Standard 10) können angehängt werden und werden, sofern konfiguriert, von ClamAV geprüft. Nachrichten können auf CRM-Datensätze verweisen.

## :material-message-text-outline: Unterhaltungen und Nachrichten

- **Direktnachrichten:** eine dauerhafte Unterhaltung pro Benutzerpaar.
- **Gruppen-Threads:** nummerierte Threads (zum Beispiel `#12`) mit eigenem Symbol, eigener Farbe, eigenem Avatar und Hintergrund. Threads haben Eigentümer und Mitglieder; der letzte Eigentümer kann nicht entfernt werden.
- **Lebenszyklus von Threads:** Threads schließen, wieder öffnen und stummschalten. Jeder Benutzer kann einen Thread archivieren; er erscheint automatisch wieder, sobald eine neue Nachricht eintrifft.
- **Formatierung:** Markdown mit Fett, Kursiv, Durchgestrichen, Code, Links, Listen und Zitaten sowie Tastenkürzel (Strg+B, Strg+I, Strg+K, Strg+E).
- **@Erwähnungen** mit eigenem Zähler für ungelesene Erwähnungen.
- **Antworten und Permalinks** zu einzelnen Nachrichten.
- **Bearbeitungsverlauf:** Bearbeitete Nachrichten behalten ihren Versionsverlauf für Administratoren; gelöschte Nachrichten werden nur als gelöscht markiert (Soft Delete).
- **Lesebestätigungen und Tippanzeigen:** gesendet (✓) und gelesen (✓✓).
- **Seitenpanels** mit einer Galerie geteilter Medien und Dokumente sowie den im Thread referenzierten CRM-Datensätzen.

## :material-account-lock-outline: Zugriff für Portalbenutzer

Portalbenutzer benötigen den Bereich **Internal Message** in ihrer Portalrolle und das Benutzerfeld **Team chat**:

| Wert | Portalbenutzer kann Nachrichten senden an |
|---|---|
| None | Niemanden (Standard). |
| With staff | Mitarbeiter, die als **Visible to portal** gekennzeichnet sind. |
| With staff and own company | Wie oben, zusätzlich Portalbenutzer desselben Accounts mit derselben Stufe. |

Felder an Mitarbeiterkonten:

| Feld | Wirkung |
|---|---|
| Visible to portal | Portalbenutzer mit Zugriff auf den Team-Chat können diese Person finden und ihr Nachrichten senden. |
| Portal sees my read receipts | Portalbenutzer sehen ✓✓, wenn diese Person ihre Nachricht gelesen hat. Andernfalls sehen sie nur „Sent“. |

Das Feld **Team chat** hat bei Mitarbeiterkonten keine Wirkung; deren Zugriff ergibt sich aus den Rollen.

## :material-lifebuoy: Kundensupport im Portal

Ein Widget mit aktivierter Option **Available in portals** ermöglicht es Portalbenutzern, im Tab *Messages* eine Support-Unterhaltung zu starten. Sie werden automatisch verifiziert und mit ihrem Kontakt und Account verknüpft. Ist beim Portalbenutzer **Keep support chat history** aktiviert, bleiben beendete Unterhaltungen in seinem Archiv sichtbar (schreibgeschützt).

Support-Unterhaltungen aus dem Portal erscheinen in der Chat Console mit der Kennzeichnung **Portal** und allen üblichen Werkzeugen. Im Portal wird eine aktive Support-Unterhaltung mit dem Badge *Live* oben in der Liste angeheftet. Artikel der Wissensdatenbank öffnen sich in einer abgeschotteten Leseansicht (Sandbox) innerhalb der Seite, ohne Skripte.

## :material-link-lock: Links zu Datensätzen im Portal

Erscheint in einer Portal-Unterhaltung (Team-Chat oder Support-Chat) ein Link zu einem CRM-Datensatz, sieht der Portalbenutzer den Namen des Datensatzes mit einem Link zur Portalansicht nur dann, wenn seine Portalrolle ihm das Lesen dieses Datensatzes erlaubt. Andernfalls wird der Link als *No access* angezeigt, sodass interne CRM-Adressen nie zu Kunden gelangen.
