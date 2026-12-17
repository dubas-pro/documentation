# Kalender

Zeigt Ihre **Termine, Anrufe und Aufgaben** an einem Ort, für ein oder mehrere Konten, und optional die Kalender Ihres Telefons.

## :material-map-marker-outline: Wo Sie ihn finden

Öffnen Sie das Seitenmenü und tippen Sie auf **Kalender**. Er erscheint, wenn Sie Termine, Anrufe oder Aufgaben lesen dürfen.

## :material-eye-outline: Ansichten

- **Monat**: ein Raster mit farbigen Punkten unter den Tagen mit Einträgen. Tippen Sie auf einen Tag, um seine Liste darunter zu sehen.
- **Agenda**: die Einträge des Monats nach Tagen gruppiert.

Mit den Pfeilen wechseln Sie den Monat, **Heute** springt zurück. Die Chips oben schalten zwischen den Ansichten sowie zwischen Terminen, Anrufen und Aufgaben um. Ein Tipp auf einen Eintrag öffnet seinen Datensatz. Aufgaben stehen an ihrem Fälligkeitstag, ganztägige Einträge zeigen „Ganztägig“.

Es werden nur Ihre eigenen Einträge angezeigt (Ihnen zugewiesen), wie der Filter „Meine“ in EspoCRM.

## :material-plus-circle-outline: Erstellen

Die Schaltfläche **+** erstellt einen Termin, einen Anruf oder eine Aufgabe (die, die Sie erstellen dürfen). Das Formular beginnt mit dem gewählten Tag: 9:00 Uhr für Termine und Anrufe, 17:00 Uhr für Aufgaben.

## :material-account-multiple-outline: Mehrere Konten

**Einstellungen → Kalender** listet Ihre Konten auf. Schalten Sie die gewünschten ein und wählen Sie die Datensatztypen. Ohne Auswahl wird nur das geöffnete Konto mit Terminen und Aufgaben angezeigt. Bei mehreren Konten haben die Punkte die Farbe des Kontos (einstellbar unter **Einstellungen → Konten**), und jede Zeile nennt ihr Konto. Ein Tipp auf den Eintrag eines anderen Kontos wechselt zuerst zu diesem Konto. Ist ein Konto nicht erreichbar, nennt eine Zeile über dem Kalender es.

## :material-wifi-off: Offline

Der letzte Stand des geöffneten Kontos wird verschlüsselt auf dem Gerät gespeichert und ohne Verbindung angezeigt, mit dem Hinweis, dass er veraltet sein kann. Andere Konten benötigen eine Verbindung.

## :material-tune: Telefonkalender (optional)

Schalten Sie **Telefonkalender** unter **Einstellungen → Kalender** ein, um die Ereignisse der auf dem Telefon gespeicherten Kalender zu sehen. Die App fragt beim Einschalten nach der Kalenderberechtigung.

- Es ist **nur lesend**. Die App schreibt nie in den Kalender Ihres Telefons.
- Nichts davon wird an ein CRM gesendet, von der App gespeichert oder in eine [Sicherung](backup.md) aufgenommen.
- Ein Eintrag öffnet sich in Ihrer Kalender-App, und sein Punkt hat die Farbe dieses Kalenders.
- **Wiederholungen ausblenden** blendet Telefonereignisse mit gleichem Titel und Beginn wie ein CRM-Eintrag aus, etwa wenn das CRM mit demselben Google-Kalender synchronisiert.
