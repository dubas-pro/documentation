# Mehrere Konten

Eine Installation der App kann beliebig viele EspoCRM-Konten verwalten: die Instanz Ihres Unternehmens, die eines Kunden, einen Testserver oder mehrere Benutzer desselben Servers. Jedes Konto ist vollständig unabhängig, daher erscheint nichts aus einem Konto in einem anderen.

## :material-account-multiple-outline: Konten hinzufügen und wechseln

- **Konto hinzufügen:** Öffnen Sie das Seitenmenü, tippen Sie auf den Kontokopf und wählen Sie **Konto hinzufügen**. Melden Sie sich wie gewohnt mit Passwort, Zwei-Faktor-Code oder SSO an.
- **Wechseln:** Tippen Sie im Seitenmenü auf den Kontokopf und wählen Sie ein anderes Konto. Die App lädt dessen Daten, Sprache, Dashboard und Einstellungen.
- **Verwalten:** Dieselbe Liste führt zu **Konten verwalten** (Einstellungen → Konten), wo Sie Namen und Farbe ändern, das Standardkonto festlegen oder sich abmelden.

## :material-account-star-outline: Das Standardkonto

Ein Konto kann als **Standard** markiert werden. Die App öffnet es beim Start ohne Nachfrage. Haben Sie mehrere Konten und keines ist Standard, zeigt die App beim Start eine Kontoauswahl, damit Sie immer bewusst wählen.

## :material-account-multiple-outline: Was zu jedem Konto gehört

Alles Folgende wird für jedes Konto getrennt gespeichert:

| Pro Konto | Details |
|-----------|---------|
| **Sprache und Formate** | Sprache sowie Datums-, Zeit-, Zahlen- und Währungsformate des CRM-Benutzers ([siehe Sprachen](languages.de.md)) |
| **Name und Farbe** | Ein Anzeigename und eine Farbe, die Avatar, Design und Android-Benachrichtigungen dieses Kontos einfärbt |
| **Dashboard** | Module, Reihenfolge, Kachel- oder Listenstil, Zähler, Schnellaktionen und die „+“-Schaltfläche |
| **Offline-Daten** | Zwischengespeicherte Datensätze und die Warteschlange wartender Änderungen |
| **Benachrichtigungen** | Ein eigener Schalter für Android-Benachrichtigungen |
| **Automatisierung** | Ein eigener Schalter und Schlüssel für Tasker / MacroDroid |
| **Gemerkte Filter und zuletzt geöffnet** | Ihre Listenfilter und die Liste „Zuletzt geöffnet“ |

Zwischengespeicherte Daten und Tokens sind verschlüsselt, und jedes Konto hat eigene Einträge. Die Abmeldung von einem Konto entfernt nur dessen Daten vom Telefon.

## :material-bell-outline: Benachrichtigungen aus allen Konten

Die Hintergrundprüfung auf neue Benachrichtigungen umfasst **alle** angemeldeten Konten, nicht nur das geöffnete. Hat ein Konto neue ungelesene Benachrichtigungen, erhalten Sie dafür eine Android-Benachrichtigung. Bei mehreren Konten nennt sie das Konto und nutzt dessen Farbe, sodass sofort erkennbar ist, woher sie kommt. Einzelne Konten können Sie unter Einstellungen → Benachrichtigungen stummschalten.

!!! note
    Im Hintergrund werden nur für das geöffnete Konto Daten synchronisiert und vorab geladen (Änderungswarteschlange und Datensätze zum Offline-Lesen). Wechseln Sie zu einem Konto, um dessen Offline-Daten zu aktualisieren.

## :material-account-multiple-outline: Kontoeinstellungen

Einstellungen → Konten → Konto antippen:

- Name und Farbe.
- Schalter für das Standardkonto.
- Dashboard-Layout dieses Kontos (für das aktive Konto).
- Schalter für Benachrichtigungen und Automatisierung.
- Abmelden. Das Sitzungs-Token auf dem Server wird (soweit möglich) ungültig gemacht, und Zwischenspeicher, Warteschlange und Einstellungen des Kontos werden vom Telefon entfernt.
