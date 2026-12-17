# Suche und Scannen

## :material-magnify: Globale Suche

![Suche](screenshots/09-search.png#only-light){ align=right width=220 }
![Suche](screenshots/dark/09-search.png#only-dark){ align=right width=220 }

Die Lupe in jeder oberen Leiste öffnet die Suche in allen Modulen, die Sie lesen dürfen. Ergebnisse erscheinen
verzögert während der Eingabe und zeigen Symbol und Namen des Moduls. Tippen Sie auf ein Ergebnis, um den Datensatz
zu öffnen.

## :material-barcode-scan: Barcode- und QR-Scanner

Die Scan-Schaltfläche im Suchfeld (oder die Aktion **Code scannen**, auch als Verknüpfung auf dem App-Symbol) öffnet
den Google-Codescanner. Der gescannte Wert wird sofort gesucht.

- Benötigt Google Play Services, aber keine Kameraberechtigung für die App.
- **Einstellungen → Daten → Teil des gescannten Codes suchen**: Ist die Option an, wird nach `%Wert%` gesucht, der
  Code darf also ein beliebiger Teil des Textes sein. Ist sie aus, wird ab dem Anfang verglichen, wie es der
  Textfilter von EspoCRM standardmäßig tut.
