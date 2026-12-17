# Wiele kont

Jedna instalacja aplikacji może obsługiwać dowolną liczbę kont EspoCRM: instancję firmową, instancję klienta, serwer testowy albo kilku użytkowników tego samego serwera. Każde konto jest w pełni niezależne, więc nic z jednego konta nie pojawia się w innym.

## :material-account-multiple-outline: Dodawanie i przełączanie kont

- **Dodanie konta:** otwórz menu boczne, dotknij nagłówka z kontem i wybierz **Dodaj konto**. Zaloguj się jak zwykle hasłem, kodem dwuskładnikowym lub przez SSO.
- **Przełączanie:** dotknij nagłówka konta w menu bocznym i wybierz inne konto. Aplikacja wczyta jego dane, język, pulpit i ustawienia.
- **Zarządzanie:** ta sama lista prowadzi do **Zarządzaj kontami** (Ustawienia → Konta), gdzie zmienisz nazwę i kolor, ustawisz konto domyślne lub wylogujesz się z konta.

## :material-account-star-outline: Konto domyślne

Jedno konto można oznaczyć jako **domyślne**. Aplikacja otwiera je na starcie bez pytania. Gdy masz kilka kont i żadne nie jest domyślne, na starcie pojawia się wybór konta, więc zawsze wybierasz świadomie.

## :material-account-multiple-outline: Co należy do każdego konta

Wszystko poniżej jest przechowywane osobno dla każdego konta:

| Osobno dla konta | Szczegóły |
|------------------|-----------|
| **Język i formaty** | Język oraz formaty daty, godziny, liczb i walut użytkownika tego CRM ([zobacz Języki](languages.md)) |
| **Nazwa i kolor** | Wyświetlana nazwa i kolor, który barwi awatar, motyw i powiadomienia Androida tego konta |
| **Pulpit** | Moduły, ich kolejność, styl kafli lub listy, liczniki, szybkie akcje i przycisk „+" |
| **Dane offline** | Zapisane rekordy i kolejka zmian oczekujących na wysłanie |
| **Powiadomienia** | Osobny przełącznik powiadomień Androida |
| **Automatyzacja** | Osobny przełącznik i klucz dla Taskera / MacroDroida |
| **Zapamiętane filtry i ostatnio otwarte** | Twoje filtry list i lista „Ostatnio otwarte" |

Zapisane dane i tokeny są szyfrowane, a każde konto ma własne wpisy. Wylogowanie z jednego konta usuwa z telefonu tylko dane tego konta.

## :material-bell-outline: Powiadomienia ze wszystkich kont

Sprawdzanie nowych powiadomień w tle obejmuje **wszystkie** zalogowane konta, nie tylko otwarte. Gdy konto ma nowe nieprzeczytane powiadomienia, dostajesz jedno powiadomienie Androida dla niego. Przy kilku kontach powiadomienie podaje nazwę konta i używa jego koloru, więc od razu widać, skąd pochodzi. Pojedyncze konta możesz wyciszyć w Ustawienia → Powiadomienia.

!!! note
    W tle synchronizowane i pobierane z wyprzedzeniem jest tylko konto, które jest otwarte (kolejka zmian i rekordy do czytania offline). Przełącz się na konto, aby odświeżyć jego dane offline.

## :material-account-multiple-outline: Ustawienia konta

Ustawienia → Konta → dotknij konta:

- Nazwa i kolor.
- Przełącznik konta domyślnego.
- Układ pulpitu tego konta (dostępny dla aktywnego konta).
- Przełączniki powiadomień i automatyzacji.
- Wylogowanie. Token sesji na serwerze jest unieważniany (w miarę możliwości), a pamięć podręczna, kolejka i ustawienia konta znikają z telefonu.
