# Automatisierung (Tasker / MacroDroid)

Ein freigegebener Empfänger erlaubt Automatisierungs-Apps, für ein Konto zu handeln.

- **Standardmäßig aus**; Aktivierung pro Konto unter Einstellungen → Automatisierung.
- Aktion: `com.example.espocrm.AUTOMATION`.
- Jeder Aufruf muss enthalten:
    - `account`: `user@host` oder die Profil-ID,
    - `key`: aus dem Sitzungs-Token abgeleitet, nie gespeichert. Kopieren Sie ihn unter Einstellungen →
      Automatisierung.
- Zusätze (Extras) sind in der Länge begrenzt und gelten als nicht vertrauenswürdig.
- Der Empfänger antwortet nur mit einem Toast, nie mit Inhalten von Datensätzen.
- Funktioniert für jedes angemeldete Konto, nur online; offline wird nichts vorgemerkt.

## :material-console: Befehle

| Befehl | Extras |
|--------|--------|
| `create_call` | `phone`, `direction` (inbound / outbound / missed), `duration_seconds`, `start_millis`, `name`, `description`, `in_list`, `create_unknown` |
| `create_task` | `name`, `description`, `due_millis` |
| `stop_timer` | keine |
| `mark_notifications_read` | keine |

Bei `create_call` wird der Kontakt (dann der Lead) anhand der letzten 9 Ziffern der Telefonnummer gefunden.
`in_list` nennt eine Zielliste von Kontakten; ist der Kontakt nicht darin, wird der Anruf übersprungen.
