# Automation (Tasker / MacroDroid)

An exported receiver lets automation apps act on an account.

- **Off by default**; enable it per account in Settings → Automation.
- Action: `com.example.espocrm.AUTOMATION`.
- Every call must carry:
    - `account`: `user@host` or the profile id,
    - `key`: derived from the session token, never stored, compared in constant time. Copy it from Settings →
      Automation.
- Extras are length-limited and treated as untrusted. The integrity check runs first.
- The receiver answers with a toast only, never with record content.
- It works on any signed-in account, online only; nothing is queued offline.

## :material-console: Commands

| Command | Extras |
|---------|--------|
| `create_call` | `phone`, `direction` (inbound / outbound / missed), `duration_seconds`, `start_millis`, `name`, `description`, `in_list`, `create_unknown` |
| `create_task` | `name`, `description`, `due_millis` |
| `stop_timer` | none |
| `mark_notifications_read` | none |

For `create_call` the contact (then the lead) is found by the last 9 digits of the phone number. `in_list` names or
identifies a contact target list; when the contact is not in it, the call is skipped.
