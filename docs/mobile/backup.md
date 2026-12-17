# Backup

**Settings → Backup** saves selected data of the app to a file and restores it later, for example on a new phone.

## :material-paperclip: What you can include

| Part | Contents |
|------|----------|
| **Local notes** | Texts, checklists and photos, active and archived |
| **App settings** | Appearance, language, notifications, offline mode |
| **Accounts** | The account list (address and user) and each account's settings: dashboard, quick actions, names, colors |

You decide for every backup which parts go in.

!!! note
    A backup **never contains passwords or session tokens**, and it never changes security settings such as the app lock. After restoring on a new phone you sign in to your accounts again.

## :material-form-textbox-password: Password

You can protect the file with a password (at least 8 characters). The file is then encrypted. **The password cannot be recovered**, so keep it safe. Without a password the file is a normal ZIP that you can open on a computer: notes are readable Markdown files with their photos.

## :material-backup-restore: Restoring

1. Choose the backup file (and enter its password if it has one).
2. Tick what to restore.
3. Notes are added to the ones you already have, nothing is overwritten. Account settings return to accounts that are already signed in; the report lists the accounts that are not. Sign in to them and restore again to get their settings back.
