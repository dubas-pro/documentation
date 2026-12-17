# Datensätze

Alles basiert auf **Metadaten**: Die App liest Metadaten, Übersetzungen und Layouts von EspoCRM, daher funktionieren
Standard- und eigene Module und Felder ohne Änderungen an der App.

## :material-format-list-bulleted: Listen

![Liste](screenshots/05-list.png#only-light){ align=right width=220 }
![Liste](screenshots/dark/05-list.png#only-dark){ align=right width=220 }

- Die Spalten stammen vom Listenlayout des Moduls in EspoCRM; Auswahlwerte mit Stil erscheinen als farbige Labels.
- **Suche**, **Sortierung**, **Hauptfilter** (z. B. „Alle“, „Offen“), **Schalterfilter** (z. B. „Nur meine“) und
  **Feldfilter** aus den Filtereinstellungen des Moduls.
- Die Liste startet mit dem Standardfilter des Moduls. Eigene Filter und Sortierung werden pro Konto und Modul
  gemerkt; **Zurücksetzen** stellt die Servervorgaben wieder her. Der Suchtext wird nicht gemerkt.
- Ergebnisse laden seitenweise; die zuletzt geladene erste Seite ist zwischengespeichert und erscheint sofort.
- Zum Aktualisieren nach unten ziehen.

### Massenaktionen

Zeile gedrückt halten, um die Auswahl zu starten. Weitere Zeilen antippen oder **Geladene auswählen** / **Alle
Ergebnisse auswählen** verwenden. Dann:

- Löschen, ein Feld gesammelt ändern, folgen / nicht mehr folgen,
- als CSV exportieren und über das Android-Teilen-Menü weitergeben.

Massenaktionen brauchen eine Verbindung und beachten Ihre Berechtigungen.

## :material-card-text-outline: Detailansicht

![Details](screenshots/06-detail.png#only-light){ align=right width=220 }
![Details](screenshots/dark/06-detail.png#only-dark){ align=right width=220 }

Die Ansicht folgt dem Detail-Layout des Moduls in EspoCRM: Panels, Tabs, Panel-Farben, Felder über volle Breite und
dynamische Sichtbarkeit. Leere Felder zeigen „Keine“; Felder mit Hinweis haben ein Info-Symbol.

- **Seitenpanel** und **untere Panels**: Beziehungen mit eigenen kompakten Listen und „Liste anzeigen“, Aktivitäten,
  Verlauf und Aufgaben.
- **Stream**: Einträge mit Anhängen, Eingabefeld mit Diktat, Markdown-Darstellung, Bearbeiten und Löschen eigener
  Einträge (Administratoren: beliebiger Einträge).
- E-Mail-Adressen und Telefonnummern sind antippbar; Adressen öffnen die Karte; URLs den Browser.

### Obere Leiste und Menü

![Menü](screenshots/07-detail-menu.png#only-light){ align=right width=220 }
![Menü](screenshots/dark/07-detail-menu.png#only-dark){ align=right width=220 }

- Stift **Bearbeiten**.
- **Timer** ▶ / ■ für Module, die der Time Tracker unterstützt.
- **Menü ⋮**: Folgen / Nicht mehr folgen, Duplizieren, Im Browser öffnen, Als PDF drucken, Löschen.
- Modul-Chips, z. B. Statuswechsel bei Aufgaben, Anrufen und Terminen.

### Als PDF drucken

Setzt das Leserecht für PDF-Vorlagen voraus. Vorlage wählen; der Server erzeugt das PDF, das sich im integrierten
Betrachter öffnet und gespeichert oder geteilt werden kann.

### Lead-Konvertierung

Leads haben den Chip **Konvertieren**: Konto, Kontakt und Verkaufschance wählen und bestätigen. Meldet EspoCRM ähnliche
Datensätze, fragt die App, ob trotzdem fortgefahren werden soll.

## :material-form-select: Formulare

![Bearbeiten](screenshots/08-edit.png#only-light){ align=right width=220 }
![Bearbeiten](screenshots/dark/08-edit.png#only-dark){ align=right width=220 }

- Editoren für Text, Zahlen, Währung, Auswahl- und Mehrfachauswahlfelder, Datum und Datum mit Uhrzeit, Ja/Nein,
  Verknüpfungen, Verknüpfung mit Elternobjekt, Mehrfachverknüpfungen (Chips und Auswahl) und Anhänge.
- Pflichtfelder und Validierungsmeldungen des Servers erscheinen am Feld.
- **Anlegen**, **Bearbeiten**, **Duplizieren** (die Kopie bereitet der Server vor) und **Löschen**.
- Ohne Verbindung werden Speichervorgänge vorgemerkt: siehe [Offline-Arbeit](offline.de.md).
