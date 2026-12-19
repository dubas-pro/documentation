---
title: Chat Console – Dubas Chat
description: Unterhaltungen in der Chat Console bearbeiten – Status, Weiterleitungen, Identitätsprüfung, Textbausteine, Sperren und Benachrichtigungen.
authors:
    - dubas s.c.
---

# Chat Console

In der Chat Console (`#ChatConsole`) bearbeiten Agenten Unterhaltungen. Sie erfordert den Bereich **Chat Console** in der Rolle des Benutzers, und Agenten sehen nur Unterhaltungen aus Widgets, in denen sie als Agenten eingetragen sind. Administratoren sehen alle Widgets.

## :material-inbox-arrow-down-outline: Posteingang

Die Seitenleiste listet **Open** (offene) und **Recent** (in den letzten 24 Stunden geschlossene) Unterhaltungen auf. Sie können nach der Nummer der Unterhaltung (`#12`), dem Namen des Besuchers, der E-Mail-Adresse oder dem Unterhaltungscode suchen. Befindet sich der Konsolen-Tab im Hintergrund, erinnert ein dezenter Ton an Unterhaltungen, die in der Warteschlange warten.

## :material-account-circle-outline: Ihr Status

Oben in der Seitenleiste legen Sie Ihren Status fest: **Available** (verfügbar), **Away** (abwesend) oder **Invisible** (unsichtbar). Der Punkt an Ihrem Avatar zeigt den aktuellen Status. Nur verfügbare Agenten erhalten neue Chats über das automatische Routing, und die Verfügbarkeit des Widgets (sowie die Entscheidungen des KI-Assistenten) hängt davon ab, ob mindestens ein Agent verfügbar ist.

Mit den Schaltflächen Glocke und Lautsprecher steuern Sie Desktop-Benachrichtigungen und Töne. Ist Ihr Browser längere Zeit inaktiv, wechselt Ihr Status automatisch auf abwesend.

## :material-list-status: Status von Unterhaltungen

| Status | Bedeutung |
|---|---|
| Bot | Der KI-Assistent spricht mit dem Besucher. |
| Waiting | Der Besucher wartet in der Warteschlange auf einen Agenten. |
| Active | Ein Agent bearbeitet die Unterhaltung. |
| Missed | Niemand hat den Chat rechtzeitig angenommen. Dem Besucher wurden das Nachrichtenformular oder der Assistent angeboten. |
| Invited | Von einem Agenten angelegt; der Kunde ist noch nicht mit dem Code beigetreten. |
| Offline | Über das Formular für Offline-Nachrichten angelegt. |
| Closed | Beendet. |

Typischer Ablauf: `Bot → Waiting → Active → Closed` oder `Waiting → Missed`.

## :material-forum-outline: Unterhaltung bearbeiten

- **Take** – übernehmen Sie eine wartende Unterhaltung, um ihr Agent zu werden.
- **Antworten** Sie im Nachrichtenfeld. Geben Sie `/` gefolgt von einem Kürzel ein, um einen [Textbaustein](#canned-responses) einzufügen.
- **Interne Notizen** sind nur für Agenten sichtbar.
- **Anhänge** und Links zu CRM-Datensätzen können Nachrichten hinzugefügt werden.
- **Typing preview** (Tippvorschau) zeigt, was der Besucher gerade tippt, sofern am Widget aktiviert.
- **AI suggestion** fordert beim KI-Assistenten einen Antwortvorschlag an, sofern am Widget ein Assistent konfiguriert ist.

## :material-page-layout-sidebar-right: Kontextpanel

Das Panel neben der Unterhaltung liefert Ihnen den vollständigen Kontext:

| Tab | Inhalt |
|---|---|
| Details | Daten des Besuchers, Verifizierungsstatus, vorgeschlagene und verknüpfte CRM-Datensätze, Antworten aus dem Formular vor dem Chat, übermittelte Formulare, Bewertung. |
| Team | Agenten in der Unterhaltung, Status der Weiterleitung, Kollegen, die online sind. |
| Session | URL und Titel der aktuellen Seite, Referrer, IP-Adresse, Browser, Standort und Zeitzone. |
| Knowledge base | Artikel suchen und an den Besucher senden. Siehe [Wissensdatenbank](knowledge-base.md). |
| Related records | CRM-Datensätze, die in der Unterhaltung erwähnt oder von Agenten manuell verknüpft wurden, mit Links zu den Nachrichten, in denen sie vorkommen. |

Links zu CRM-Datensätzen, die in Nachrichten eingefügt werden (vollständige URLs oder `#Entity/view/id`), werden automatisch erkannt. Jeder Benutzer sieht den Namen des Datensatzes nur, wenn er Zugriff darauf hat; andernfalls zeigt der Link *No access* an.

## :material-dots-vertical: Menü der Unterhaltung (⋮)

| Aktion | Beschreibung |
|---|---|
| Transfer | Die Unterhaltung an einen anderen Agenten weiterleiten. Je nach Einstellung *Transfer acceptance* muss der Ziel-Agent die Weiterleitung annehmen. |
| Participants | Einen weiteren Agenten zur Unterhaltung einladen, ohne sie weiterzuleiten. |
| Leave conversation | Eine Unterhaltung verlassen, der Sie als Teilnehmer beigetreten sind. |
| Send verification code | Sendet einen Einmalcode an die E-Mail-Adresse oder Telefonnummer des CRM-Datensatzes, der zum Besucher passt. |
| Confirm identity | Den Besucher manuell als verifiziert kennzeichnen, nachdem Sie seine Identität selbst geprüft haben. |
| Send form | Den Besucher bitten, ein [Chat-Formular](forms.md) auszufüllen. |
| Create ticket | Aus der Unterhaltung einen Fall (Case) oder ein Ticket anlegen. |
| Hand over to the assistant | Die Unterhaltung an den KI-Assistenten zurückgeben. Verfügbar für den Agenten, der den Chat bearbeitet (oder einen Administrator), wenn am Widget ein Assistent konfiguriert ist. Sie verlassen dabei die Unterhaltung. |
| Ignore or block visitor… | Eine [Sperre](#ignoring-and-blocking) anlegen. |
| Conversation language | Die Sprache für Systemnachrichten und den KI-Assistenten ändern. |
| Open record | Den Datensatz der Unterhaltung in EspoCRM öffnen. |

## :material-shield-account-outline: Identität und CRM-Datensätze

Die von einem Besucher eingegebene E-Mail-Adresse ist **nicht vertrauenswürdig**. Stimmt sie mit einem bestehenden Kontakt, Lead oder Account überein, wird der Datensatz nur als *Vorschlag* angezeigt. Die Unterhaltung wird erst dann mit ihm verknüpft und sein Verlauf sichtbar, wenn die Identität bestätigt wurde durch:

- den Verifizierungscode (aus der Konsole gesendet),
- einen Unterhaltungscode, den der Agent an die E-Mail-Adresse des Datensatzes gesendet hat,
- die Website, die einen angemeldeten Benutzer als verifiziert kennzeichnet (siehe [Einbettung](embedding.md#logged-in-users)),
- die manuelle Bestätigung der Identität durch einen Agenten.

Die Zustellung von Verifizierungs- und Unterhaltungscodes per E-Mail oder SMS übernehmen Ihre eigenen Hooks. Siehe [Hooks und Ereignisse](hooks-and-events.md#delivering-codes).

## :material-email-plus-outline: Unterhaltung anlegen (Einladung)

**Create conversation** startet einen Chat mit einem bestehenden Kontakt oder Lead. Sie wählen das Widget, schreiben die erste Nachricht und erhalten einen Code und einen Link. Der Kunde öffnet den Link (oder gibt den Code im Widget ein), um beizutreten. Ist ein Zustellungs-Hook eingerichtet, kann der Code automatisch an den Kunden gesendet werden.

## :material-account-eye-outline: Besucher auf der Website

Ist **Track visitors** an einem Widget aktiviert, zeigt die Konsole die Besucher an, die gerade auf Ihrer Website surfen, und Sie können ihnen eine proaktive Einladung senden.

## :material-text-box-multiple-outline: Textbausteine { #canned-responses }

*Chat Canned Responses* sind wiederverwendbare Nachrichten (Textbausteine).

| Feld | Beschreibung |
|---|---|
| Shortcut | Einfügen mit `/shortcut` in der Konsole. |
| Text | Unterstützt Variablen: `{{visitor.name}}`, `{{visitor.firstName}}`, `{{visitor.lastName}}`, `{{visitor.email}}`, `{{visitor.country}}`, `{{agent.name}}`, `{{agent.firstName}}`, `{{conversation.number}}`, `{{widget.name}}`, `{{date}}`. |
| Shared | Nicht aktiviert: nur für den Eigentümer sichtbar. |
| Widgets | Leer: in allen Widgets verfügbar. |

## :material-account-switch-outline: Agenten-Aliase

Mit *Chat Agent Aliases* kann ein Agent gegenüber Kunden unter einem anderen Namen, Titel und Avatar auftreten, zum Beispiel „Anna – Kundensupport“. Kennzeichnen Sie einen Alias als Standard. Lassen Sie *Widgets* leer, um den Alias in allen Widgets zu verwenden.

## :material-cancel: Ignorieren und Blockieren { #ignoring-and-blocking }

Eine *Chat Ban* (Sperre) beschränkt ein Gerät, eine E-Mail-Adresse, eine E-Mail-Domain oder eine IP-Adresse bzw. ein Netzwerk (CIDR, zum Beispiel `1.2.3.0/24`). Über das Konsolenmenü angelegte Sperren übernehmen die Daten des Besuchers aus der Unterhaltung.

| Modus | Wirkung |
|---|---|
| Ignore | Der Besucher kann weiterhin chatten, seine Unterhaltungen werden den Agenten jedoch nicht angekündigt. |
| Block | Der Besucher kann keine Unterhaltungen starten. |

Lassen Sie *Expires* leer für eine dauerhafte Einschränkung und *Widgets* leer, um sie auf alle Widgets anzuwenden. Agenten können nur ihre eigenen Sperren aufheben; globale Sperren werden von Administratoren verwaltet.

!!! warning "IP-Sperren hinter einem Proxy"
    Sind keine vertrauenswürdigen Proxys konfiguriert, scheinen möglicherweise alle Besucher von derselben IP-Adresse zu kommen, und eine IP-Sperre würde alle blockieren. Siehe [Konfiguration](configuration.md#trusted-proxies).

## :material-bell-outline: Benachrichtigungen

- **In EspoCRM**: eine Benachrichtigung zu jeder neuen wartenden Unterhaltung.
- **Desktop-Benachrichtigungen**: werden auf jeder EspoCRM-Seite angezeigt, solange EspoCRM in einem Tab geöffnet ist.
- **Push-Benachrichtigungen**: werden auch zugestellt, wenn EspoCRM geschlossen ist. Aktivieren Sie sie über die Glocken-Schaltfläche; der Browser fragt nach der Berechtigung. Die Schlüssel werden bei der ersten Verwendung automatisch erzeugt.

Nur ein EspoCRM-Tab spielt Töne ab und zeigt Desktop-Benachrichtigungen an, auch wenn mehrere Tabs geöffnet sind. Push-Benachrichtigungen werden nicht gesendet, solange Sie in EspoCRM aktiv sind, damit Sie nicht doppelt benachrichtigt werden. Abonnements nicht mehr genutzter Geräte werden automatisch entfernt, und beim Abmelden wird das Abonnement des jeweiligen Geräts gelöscht.
