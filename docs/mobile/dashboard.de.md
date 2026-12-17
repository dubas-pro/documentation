# Dashboard

![Dashboard](screenshots/01-dashboard.png#only-light){ align=right width=220 }
![Dashboard](screenshots/dark/01-dashboard.png#only-dark){ align=right width=220 }

Das Dashboard ist **pro Konto** einstellbar: Module, Reihenfolge, Kacheln oder Liste, Zähler und Schnellaktionen
werden für jedes Konto getrennt gespeichert.

## :material-view-grid-outline: Modulkacheln

![Kachelmenü](screenshots/04-tile-menu.png#only-light){ align=right width=220 }
![Kachelmenü](screenshots/dark/04-tile-menu.png#only-dark){ align=right width=220 }

- Jede Kachel zeigt das Font-Awesome-Symbol des Moduls in seiner EspoCRM-Farbe und optional die Anzahl der
  Datensätze.
- Solange Sie keine Module gewählt haben, zeigt das Dashboard Konten, Kontakte, Leads, Verkaufschancen und Aufgaben
  (soweit lesbar), sonst die ersten Tabs Ihrer EspoCRM-Navigation.
- **Kachel gedrückt halten und ziehen**, um die Reihenfolge zu ändern. Gedrückt halten ohne Bewegung öffnet ein Menü:
    - **Verschieben**: Kachel auf den Platz einer anderen ziehen, dann **Fertig** tippen.
    - **Vom Dashboard entfernen**: Zurückholen im Dashboard-Layout.

## :material-lightning-bolt-outline: Schnellaktionen

![Schnellaktionen](screenshots/02-quick-actions.png#only-light){ align=right width=220 }
![Schnellaktionen](screenshots/dark/02-quick-actions.png#only-dark){ align=right width=220 }

Schaltflächen unter der Begrüßung. Sie wählen, welche erscheinen, in welcher Reihenfolge und wie sie aussehen.

| Aktion | Was sie tut |
|--------|-------------|
| Sprachnotiz | Notiz diktieren und als Stream-Eintrag zu einem Datensatz oder im eigenen Stream speichern |
| Dokument scannen | Öffnet den Google-Dokumentenscanner und übergibt das PDF an den Teilen-Bildschirm |
| Datei vom Telefon hinzufügen | Wählt Dateien und übergibt sie an den Teilen-Bildschirm |
| Code scannen | Startet den Barcode-/QR-Scanner und sucht den Code |
| Foto aufnehmen | Kamera, dann Teilen-Bildschirm, um das Foto einem Datensatz anzuhängen |
| Zuletzt geöffnet | Zuletzt geöffnete Datensätze (pro Konto) |

Scannen und Hochladen setzen das Recht zum Anlegen von Dokumenten voraus; die übrigen Aktionen sind immer verfügbar.

Das Aussehen wählen Sie unter **Dashboard-Layout → Darstellung der Aktionen**:

- **Zeile**: eine seitlich scrollbare Zeile.
- **Umbruch**: Schaltflächen auf mehreren Zeilen.
- **Menü**: eine Schaltfläche „Schnellaktionen“ mit Auswahlliste.

![Layout](screenshots/10-dashboard-layout.png#only-light){ align=right width=220 }
![Layout](screenshots/dark/10-dashboard-layout.png#only-dark){ align=right width=220 }

## :material-lightning-bolt-outline: „+“-Schnellanlage

![Anlegen-Menü](screenshots/03-create-menu.png#only-light){ align=right width=220 }
![Anlegen-Menü](screenshots/dark/03-create-menu.png#only-dark){ align=right width=220 }
![Einstellungen Anlegen](screenshots/11-dashboard-layout-create.png#only-light){ align=right width=220 }
![Einstellungen Anlegen](screenshots/dark/11-dashboard-layout-create.png#only-dark){ align=right width=220 }

Eine optionale runde Schaltfläche, um in einem gewählten Modul einen Datensatz anzulegen. Sie ist **standardmäßig
aus**; aktivieren Sie sie im Dashboard-Layout und haken Sie die Module für ihr Menü an. Angeboten werden nur Module,
in denen Ihre Rolle das Anlegen erlaubt.

## :material-apps: Verknüpfungen auf dem App-Symbol

Halten Sie das App-Symbol auf dem Startbildschirm gedrückt: **Sprachnotiz**, **Dokument scannen**, **Datei
hinzufügen** und **Code scannen**. Die App öffnet sich (nach dem Entsperren, falls die App-Sperre aktiv ist) und
startet die Aktion. „Code scannen“ öffnet direkt den Scanner.

## :material-timer-outline: Timer starten

Ist das Time-Tracker-Modul vorhanden, steht die Schnellaktion **Zeiterfassung starten** zur Verfügung, solange kein Timer läuft. Wählen Sie ein Modul, suchen Sie einen Datensatz und tippen Sie darauf; der Timer startet sofort.

## :material-timer-outline: Laufender Timer

Läuft ein Timer (Time-Tracker-Modul), zeigt eine Karte oben die Uhr, die Schaltfläche **Stopp** und, falls
vorhanden, den Schalter **Abrechenbar**. Siehe [Zeiterfassung](time-tracking.de.md).

## :material-refresh: Aktualisieren

Nach unten ziehen, um Zähler, Metadaten und Timer zu aktualisieren.
