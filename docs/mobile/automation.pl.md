# Automatyzacja (Tasker / MacroDroid)

Eksportowany odbiornik pozwala aplikacjom do automatyzacji działać na koncie.

- **Domyślnie wyłączony**; włączasz go dla konta w Ustawienia → Automatyzacja.
- Akcja: `com.example.espocrm.AUTOMATION`.
- Każde wywołanie musi zawierać:
    - `account`: `user@host` lub identyfikator profilu,
    - `key`: wyprowadzony z tokenu sesji, nigdy nie zapisywany, porównywany w stałym czasie. Skopiujesz go w
      Ustawienia → Automatyzacja.
- Dodatki (extras) mają ograniczoną długość i są traktowane jako niezaufane. Najpierw działa kontrola integralności.
- Odbiornik odpowiada tylko komunikatem toast, nigdy treścią rekordów.
- Działa na każdym zalogowanym koncie, tylko online; nic nie jest kolejkowane offline.

## :material-console: Polecenia

| Polecenie | Dodatki |
|-----------|---------|
| `create_call` | `phone`, `direction` (inbound / outbound / missed), `duration_seconds`, `start_millis`, `name`, `description`, `in_list`, `create_unknown` |
| `create_task` | `name`, `description`, `due_millis` |
| `stop_timer` | brak |
| `mark_notifications_read` | brak |

W `create_call` kontakt (potem lead) jest szukany po ostatnich 9 cyfrach numeru. `in_list` to nazwa lub identyfikator
listy docelowej kontaktu; jeśli kontaktu nie ma na liście, połączenie jest pomijane.
