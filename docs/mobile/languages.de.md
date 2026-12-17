# Sprachen

Die App hat keine eigene Sprache, die von EspoCRM unabhängig wäre. Sie spricht die Sprache **Ihres CRM-Benutzers**: Modulnamen, Feldbezeichnungen, Auswahlwerte, Meldungen und Formate stammen aus Ihrer EspoCRM-Instanz, genau wie im Browser.

## :material-translate: Woher die Sprache kommt

- Die Sprache wird aus den EspoCRM-Einstellungen des Benutzers gelesen. Hat der Benutzer keine, gilt die Standardsprache der Instanz und zuletzt die auf dem Anmeldebildschirm gewählte Sprache.
- Da die Übersetzungen vom Server kommen, **erscheinen auch Ihre Anpassungen**: umbenannte Module, eigene Felder und eigene Auswahlwerte werden mit den in EspoCRM definierten Bezeichnungen angezeigt.
- Menüs, Dialoge und Schaltflächen der App folgen derselben Sprache. Die wenigen reinen App-Texte, die EspoCRM nicht liefert (etwa in den Einstellungen), sind auf Polnisch und Englisch übersetzt.

## :material-translate: Unterschiedliche Sprachen für unterschiedliche Konten

Die Sprache gehört zum CRM-Benutzer, daher kann jedes Konto eine eigene haben. Sie können beim Kunden auf Englisch und im eigenen Unternehmen auf Polnisch arbeiten, und die App wechselt die gesamte Oberfläche mit dem Konto. Die Übersetzungen jeder Sprache werden zudem im Zwischenspeicher gehalten, sodass der Wechsel schnell geht.

## :material-translate: Sprache ändern

Einstellungen → Sprache → **App- und CRM-Sprache** zeigt alle in EspoCRM verfügbaren Sprachen, jeweils unter ihrem eigenen Namen. Nach der Auswahl:

1. Speichert die App die Sprache in den Einstellungen Ihres CRM-Benutzers auf dem Server.
2. Werden die Übersetzungen dieser Sprache geladen, und die Oberfläche startet darin neu.

!!! note
    Da die Sprache in Ihrem EspoCRM-Benutzer gespeichert ist, **gilt dieselbe Änderung auch für die Webversion von EspoCRM** dieses Benutzers. Das ist gewollt: Sie sehen überall dieselbe Sprache. Sollen App und Browser unterschiedlich sein, nutzen Sie für die App einen eigenen Benutzer.

Auf dem Anmeldebildschirm können Sie schon vor der Anmeldung eine Sprache wählen. Nach der Anmeldung übernimmt die Sprache des Benutzers.

## :material-file-export-outline: Formate

Datum, Uhrzeit, Zahlen, Währungen, Namen und Adressen folgen Ihren **EspoCRM-Einstellungen** (Datumsformat, Zeitformat, Dezimal- und Tausendertrennzeichen, Standardwährung), nicht den Regionseinstellungen des Telefons. Ein Datensatz sieht in der App und im Browser gleich aus.

Zeiten speichert der Server in UTC, und sie werden in der **Zeitzone Ihres Geräts** angezeigt, sodass ein Termin um 10:00 im Browser auf dem Telefon zur richtigen Ortszeit erscheint.
