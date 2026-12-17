# Pierwsze kroki

## :material-login: Logowanie

1. Wpisz **adres serwera** (ten sam co w przeglądarce), **nazwę użytkownika** i **hasło**.
2. Jeśli konto ma uwierzytelnianie dwuskładnikowe, aplikacja poprosi o kod w drugim kroku.
3. Dla logowania jednokrotnego (SSO), LDAP i innych metod, które oferuje strona logowania EspoCRM, wybierz
   **Zaloguj przez stronę EspoCRM**. Strona otworzy się w zabezpieczonym widoku WWW w aplikacji, a po zakończeniu
   aplikacja przejmie sesję.

Hasło **nie jest nigdy zapisywane**. Po zalogowaniu aplikacja trzyma tylko token, zaszyfrowany kluczem z Android
Keystore.

### Uwagi o SSO

- Obsługiwane są okna pop-up używane przez logowanie OIDC w EspoCRM.
- Passkeys (WebAuthn) działają w widoku WWW, jeśli obsługuje je Twój dostawca logowania.
- Widok WWW nie ma mostków JavaScript ani dostępu do plików, a po zamknięciu czyści ciasteczka i dane.

## :material-account-multiple-outline: Wiele kont

To krótkie podsumowanie; szczegóły w [Wiele kont](accounts.md).

Aplikacja może trzymać kilka kont naraz, np. firmowe i klienta.

- Otwórz menu i dotknij nagłówka z kontem, aby przełączyć konto, dodać nowe lub zarządzać kontami.
- Jedno konto może być **domyślne**: otwiera się na starcie bez pytania.
- Każde konto ma własną pamięć podręczną, ustawienia, pulpit, nazwę i kolor. Kolor barwi awatar, motyw i
  powiadomienia Androida tego konta.

### Ustawienia konta

Ustawienia → Konta → dotknij konta:

- **Nazwa i kolor** widoczne na pulpicie i w menu.
- Przełącznik **konta domyślnego**.
- **Układ pulpitu** tego konta (dostępny dla aktywnego konta).
- Przełączniki **powiadomień** i **automatyzacji** dla tego konta.
- **Wylogowanie** z konta. Token na serwerze jest unieważniany (w miarę możliwości), a pamięć podręczna, kolejka i
  ustawienia konta znikają z urządzenia.

## :material-alert-circle-outline: Błędy sesji

- Odrzucony token (401) wylogowuje konto i wraca do ekranu logowania.
- Brak uprawnień (403) pokazuje komunikat „brak uprawnień" zamiast awarii.

## :material-account-group-outline: Portal klienta

Jeśli Twój EspoCRM ma portal klienta, wpisz jego adres (np. `firma.pl/portal/`) jako serwer i zaloguj się użytkownikiem portalowym. Zobaczysz to, co pokazuje portal: rekordy i pola dozwolone dla Twojej roli portalowej.
