# Benachrichtigungen

## :material-cellphone: In der App

Die Glocke in jeder oberen Leiste zeigt die Zahl ungelesener Benachrichtigungen. Solange die App sichtbar ist, wird
der Zähler im in EspoCRM eingestellten Intervall abgefragt (mindestens alle 30 Sekunden).

Die Liste versteht Zuweisungen, Einträge, Erwähnungen, Statusänderungen, Reaktionen, empfangene E-Mails und
Systemmeldungen. Tippen Sie auf eine Benachrichtigung, um den Datensatz zu öffnen. **Alle als gelesen markieren**
finden Sie in der oberen Leiste.

### Gruppierte Benachrichtigungen

Haben Sie in EspoCRM das Gruppieren aktiviert, erscheint eine Gruppe als eine Zeile (z. B. „3 neue E-Mails“). Tippen
Sie darauf, um die enthaltenen Benachrichtigungen aufzuklappen; jede öffnet ihren Datensatz.

## :material-android: Android-Benachrichtigungen

Ein Hintergrundjob prüft **jedes** angemeldete Konto etwa alle 15 Minuten, auch bei geschlossener App, und sendet eine
Android-Benachrichtigung pro Konto, wenn die Zahl ungelesener wächst.

- Auf dem Sperrbildschirm privat; bei mehreren Konten nennt die Benachrichtigung das Konto und nutzt dessen Farbe.
- Einstellungen → Benachrichtigungen: Hauptschalter, **Inhalt ausblenden** (nur allgemeiner Text), ein Schalter pro
  Konto und eine **Testbenachrichtigung**. Android 13 und neuer fragt nach der Berechtigung.
- Benachrichtigungen enthalten nie Inhalte von Datensätzen, nur eine Zahl und den Kontonamen.
- Der Job wird nach einem Neustart des Telefons neu geplant.

!!! note
    Sofortige Zustellung würde einen dauerhaften Vordergrunddienst erfordern. Die App nutzt bewusst den
    15-Minuten-Job.
