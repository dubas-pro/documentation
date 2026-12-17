# Erste Schritte

## :material-login: Anmeldung

1. Geben Sie die **Serveradresse** (wie im Browser), Ihren **Benutzernamen** und Ihr **Passwort** ein.
2. Ist die Zwei-Faktor-Authentifizierung aktiv, fragt die App in einem zweiten Schritt nach dem Code.
3. Für Single Sign-on (SSO), LDAP und weitere Methoden der EspoCRM-Anmeldeseite wählen Sie **Über die EspoCRM-Seite
   anmelden**. Die Seite öffnet sich in einer gesicherten Webansicht innerhalb der App; danach übernimmt die App die
   Sitzung.

Das Passwort wird **nie gespeichert**. Nach der Anmeldung behält die App nur ein Sitzungs-Token, verschlüsselt mit
einem Schlüssel aus dem Android Keystore.

### Hinweise zu SSO

- Die von der EspoCRM-Anmeldung genutzten OIDC-Pop-up-Fenster werden unterstützt.
- Passkeys (WebAuthn) funktionieren in der Webansicht, wenn Ihr Identitätsanbieter sie unterstützt.
- Die Webansicht hat keinen Dateizugriff und löscht beim Schließen Cookies und Daten.

## :material-account-multiple-outline: Mehrere Konten

Das ist eine kurze Zusammenfassung; Details unter [Mehrere Konten](accounts.de.md).

Die App kann mehrere Konten gleichzeitig verwalten, z. B. ein Firmen- und ein Kundenkonto.

- Öffnen Sie das Menü und tippen Sie auf den Kontokopf, um zu wechseln, ein Konto hinzuzufügen oder Konten zu
  verwalten.
- Ein Konto kann das **Standardkonto** sein: Es öffnet sich beim Start ohne Nachfrage.
- Jedes Konto hat eigenen Zwischenspeicher, eigene Einstellungen, ein eigenes Dashboard, einen Namen und eine Farbe.
  Die Farbe färbt Avatar, Design und Android-Benachrichtigungen dieses Kontos.

### Kontoeinstellungen

Einstellungen → Konten → Konto antippen:

- **Name und Farbe**, sichtbar im Dashboard und im Menü.
- Schalter **Standardkonto**.
- **Dashboard-Layout** dieses Kontos (für das aktive Konto).
- Schalter für **Benachrichtigungen** und **Automatisierung** dieses Kontos.
- **Abmelden**: Das Token auf dem Server wird (soweit möglich) ungültig gemacht; Zwischenspeicher, Warteschlange und
  Einstellungen des Kontos werden vom Gerät entfernt.

## :material-alert-circle-outline: Sitzungsfehler

- Ein abgelehntes Token (401) meldet das Konto ab und führt zur Anmeldung zurück.
- Fehlende Berechtigungen (403) zeigen die Meldung „keine Berechtigung“ statt eines Absturzes.

## :material-account-group-outline: Kundenportal

Hat Ihr EspoCRM ein Kundenportal, geben Sie dessen Adresse (zum Beispiel `firma.de/portal/`) als Server ein und melden Sie sich mit Ihrem Portalbenutzer an. Sie sehen, was das Portal Ihnen zeigt: die Datensätze und Felder, die Ihre Portalrolle erlaubt.
