# Offline-Arbeit

## :material-cached: Zwischenspeicher

Zuletzt abgerufene Listen und Datensätze liegen in einer lokalen Datenbank, pro Konto verschlüsselt. Bildschirme
zeigen zuerst die gespeicherten Daten und aktualisieren sie dann aus dem Netz. Daten vom Gerät tragen den Hinweis
„möglicherweise veraltet“ mit dem Speicherzeitpunkt. Ein Banner zeigt, wie viele Änderungen auf das Senden warten.

## :material-wifi-off: Offline schreiben

Anlegen, Ändern und Löschen von Datensätzen sowie reine Text-Einträge im Stream, die bei nicht erreichbarem Server
erfolgen, werden sofort im lokalen Speicher angewendet und in eine Warteschlange gestellt.

- Offline angelegte Datensätze erhalten eine vorläufige Kennung, die nach dem Senden durch die echte ersetzt wird.
- Die Warteschlange wird der Reihe nach gesendet, sobald ein Netz da ist, auch per Hintergrundjob.
- Netz- und Serverfehler sowie eine abgelaufene Sitzung stoppen den Lauf und wiederholen ihn später. Abgelehnte
  Einträge (Berechtigung, Validierung, nicht gefunden) werden als **fehlgeschlagen** markiert.
- Einstellungen → Offline-Daten zeigt die Warteschlange; Einträge können wiederholt oder verworfen werden.
- Konfliktregel: **Letzter Schreibvorgang gewinnt**, je Feld.

## :material-download-outline: Vorabladen

Alle 6 Stunden (standardmäßig nur im WLAN) lädt die App die 50 neuesten Datensätze Ihrer Dashboard-Module mit den
Feldern des Detail- und Listenlayouts. Anhänge, Streams und Beziehungspanels werden nie geladen, und Datensätze mit
wartenden Änderungen werden nicht überschrieben. Auswahlfelder durchsuchen offline die gespeicherte Liste.

## :material-wifi-off: Wissensdatenbank offline

Dürfen Sie Artikel der Wissensdatenbank lesen, bieten **Einstellungen → Offline-Daten** die Option **Wissensdatenbank offline**. Ist sie an, speichert die App die **veröffentlichten** Artikel samt Text auf dem Gerät, sodass Sie sie ohne Verbindung lesen können, etwa beim Kunden ohne Empfang.

- Standardmäßig werden **alle Kategorien** gespeichert. Schalten Sie **Alle Kategorien** aus und haken Sie nur die benötigten an.
- Die Auswahl gilt **pro Konto** und hängt von Ihren Berechtigungen ab: Sie erhalten nur Kategorien und Artikel, die Sie lesen dürfen.
- Die Artikel werden mit den übrigen Offline-Daten aktualisiert (alle paar Stunden, standardmäßig nur im WLAN) und über **Jetzt synchronisieren**.
- Gespeichert wird nur der Text. Anhänge und Bilder in Artikeln werden nicht geladen, und die gespeicherte Kopie ist wie die übrigen Offline-Daten verschlüsselt.
- Bis zu 1000 Artikel werden gehalten. Die Option setzt den Hauptschalter für Offline-Daten voraus.

## :material-playlist-check: Benötigt eine Verbindung

Globale Suche, Anmeldung, Sprachwechsel, Anhänge, Bearbeiten und Löschen von Stream-Einträgen, Zeiterfassungs-
Aktionen, Aktualisieren der Metadaten, Massenaktionen und PDF-Druck.
