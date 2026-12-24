---
title: Konfiguracja – Dubas Open Banking
description: Rejestracja aplikacji w Enable Banking, dodanie danych do EspoCRM, połączenie z bankiem i odnawianie zgody w rozszerzeniu Dubas Open Banking.
authors:
    - dubas s.c.
---

# Konfiguracja

Konfigurację wykonuje jednorazowo administrator. Obejmuje ona rejestrację aplikacji w Enable Banking, dodanie jej danych do EspoCRM oraz połączenie z bankiem.

## :material-numeric-1-circle-outline: Sprawdź adres strony (Site URL)

Przejdź do **Administracja → Ustawienia** i upewnij się, że pole **Site URL** zawiera dokładnie ten adres, pod którym otwierasz EspoCRM, np. `https://crm.example.com`. Po autoryzacji bank przekierowuje Cię z powrotem pod ten adres.

Adres przekierowania (redirect URL) to Site URL z dopisanym `/api/v1/OpenBanking/callback`:

```text
https://crm.example.com/api/v1/OpenBanking/callback
```

## :material-numeric-2-circle-outline: Zarejestruj aplikację w Enable Banking

1. Zaloguj się do [Enable Banking](https://enablebanking.com/sign-in/). Konto zostanie utworzone przy pierwszym logowaniu.
2. Otwórz **API applications** i dodaj nową aplikację.
3. Wybierz środowisko:
    - **Sandbox** – dostęp wyłącznie do banków testowych. Pozwala wypróbować rozszerzenie bez prawdziwych danych.
    - **Production** – dostęp do prawdziwych banków. Zobacz [Dostęp produkcyjny](#production-access).
4. Pozostaw domyślną opcję generowania klucza prywatnego.
5. Wpisz nazwę aplikacji. Będzie ona wyświetlana podczas udzielania zgody.
6. Dodaj adres przekierowania z kroku 1.
7. Uzupełnij pozostałe pola i zarejestruj aplikację.

Przeglądarka pobierze plik `.pem` z kluczem prywatnym. Nazwa pliku to identyfikator aplikacji.

!!! warning
    Zachowaj klucz prywatny w tajemnicy. Nigdy nie wysyłaj go e-mailem ani przez komunikator. W razie jego utraty lub ujawnienia zarejestruj nową aplikację.

### Dostęp produkcyjny {#production-access}

Nowa aplikacja produkcyjna jest nieaktywna. Można ją aktywować na dwa sposoby:

- **Tryb ograniczony.** Kliknij **Activate by linking accounts** w panelu Enable Banking i powiąż własne rachunki bankowe. Dostępne będą tylko powiązane rachunki. Ten tryb jest przeznaczony do testów i indywidualnego, niekomercyjnego użytku. Zobacz [instrukcję Enable Banking](https://enablebanking.com/docs/api/linked-accounts/).
- **Pełny dostęp.** Wymaga umowy z Enable Banking i weryfikacji firmy (KYB). Jest niezbędny do regularnego korzystania w firmie.

Powiązanie rachunku nie łączy go z EspoCRM. Nadal musisz wykonać poniższe kroki.

### Przejście z sandboxa na produkcję

Aplikacje sandbox i produkcyjne są od siebie niezależne i mają różne identyfikatory oraz klucze prywatne. Po zakończeniu testów:

1. Zarejestruj aplikację produkcyjną z tym samym adresem przekierowania.
2. Dodaj ją w EspoCRM jako nową aplikację Enable Banking.
3. Utwórz nowe połączenie bankowe, które z niej korzysta.
4. Rozłącz i usuń połączenie testowe.

Transakcje zaimportowane z sandboxa nie są usuwane automatycznie. Zalecamy testowanie na osobnej instancji EspoCRM.

## :material-numeric-3-circle-outline: Dodaj dane aplikacji do EspoCRM

1. Przejdź do **Administracja → Aplikacje Enable Banking** i kliknij **Utwórz aplikację**.
2. Wpisz nazwę.
3. W polu **ID aplikacji** wpisz identyfikator z Enable Banking.
4. W polu **Klucz prywatny** wklej całą zawartość pliku `.pem`. Aby ją skopiować, otwórz plik w edytorze tekstu.
5. Zapisz rekord.

Klucz prywatny jest przechowywany w postaci zaszyfrowanej i nie jest już nigdy wyświetlany. Pole **Adres przekierowania** pokazuje adres, który należy zarejestrować w Enable Banking. Jeśli autoryzacja się nie powiedzie, porównaj oba adresy.

## :material-numeric-4-circle-outline: Utwórz połączenie bankowe

1. Otwórz **Połączenia bankowe** i utwórz nowy rekord. Jeśli tej zakładki nie ma w menu, dodaj ją w **Administracja → Interfejs użytkownika**.
2. Wybierz aplikację, kraj i rodzaj rachunku (*Firmowy* lub *Osobisty*).
3. Wybierz swój bank z listy.
4. Opcjonalnie ustaw pole **Importuj od** – datę, od której transakcje zostaną zaimportowane przy pierwszej synchronizacji. Jeśli pole pozostanie puste, zaimportowane zostaną transakcje z ostatnich 30 dni. Banki mogą ograniczać dostępną historię.
5. Jeśli korzystasz z Sales Pack, wybierz **Metodę płatności**. Zobacz [Płatności Sales Pack](allocation.md#sales-pack-payments).
6. Zapisz rekord.

!!! note
    Aplikacji, kraju, rodzaju rachunku i banku nie można później zmienić. Aby korzystać z innego banku, utwórz kolejne połączenie.

## :material-numeric-5-circle-outline: Połącz bank

1. Otwórz połączenie i kliknij **Połącz bank**.
2. Zaloguj się do banku i udziel zgody.
3. Nastąpi przekierowanie z powrotem do EspoCRM. Status zmieni się na **Aktywne**, a poniżej pojawią się Twoje rachunki bankowe.
4. Aby od razu zaimportować transakcje, wybierz **Synchronizuj teraz** z menu obok przycisku **Edytuj**.

Autoryzację należy zakończyć w ciągu godziny, w tej samej przeglądarce i jako ten sam użytkownik EspoCRM.

![Aktywne połączenie bankowe w EspoCRM z powiązanymi rachunkami](images/connection.png)

## :material-autorenew: Odnawianie zgody

Zgoda bankowa jest ważna przez ograniczony czas, zazwyczaj do 180 dni. Data wygaśnięcia jest widoczna w polu **Zgoda ważna do**.

Użytkownik, który utworzył połączenie, otrzymuje powiadomienie 14 dni przed wygaśnięciem zgody. Aby ją odnowić, otwórz to samo połączenie i ponownie kliknij **Połącz bank**. Istniejące rachunki i transakcje zostają zachowane, a transakcje nie są duplikowane.

## :material-link-off: Rozłączanie banku

Wybierz **Rozłącz** z menu połączenia. Zgoda zostanie wycofana, a import zatrzymany. Zaimportowane transakcje pozostają w systemie. Usunięcie połączenia również wycofuje zgodę.
