---
title: Transakcje bankowe – Dubas Open Banking
description: Jak Dubas Open Banking importuje transakcje i salda do EspoCRM: harmonogram synchronizacji, limity zapytań banków, pola i statusy transakcji.
authors:
    - dubas s.c.
---

# Transakcje bankowe

Zaimportowane transakcje są dostępne w dwóch miejscach:

- Na liście **Transakcje bankowe**, która zawiera transakcje ze wszystkich rachunków.
- W panelu **Transakcje bankowe** na każdym rachunku bankowym.

![Rachunek bankowy w EspoCRM z zaimportowanymi transakcjami](images/bank-account.png)

## :material-sync: Kiedy transakcje są importowane

Zadanie zaplanowane *Sync Open Banking Transactions* uruchamia się 4 razy dziennie, co 6 godzin. Możesz też wybrać **Synchronizuj teraz** na połączeniu bankowym.

Transakcja pojawia się w EspoCRM dopiero po zaksięgowaniu jej przez bank. Transakcje oczekujące nie są importowane, ponieważ ich szczegóły mogą się jeszcze zmienić. Czas księgowania zależy od banku.

!!! note "Limity zapytań"
    Wiele banków pozwala na około 4 automatyczne zapytania dziennie. **Synchronizuj teraz** wlicza się do tego samego limitu. Po jego przekroczeniu rachunek zostaje wstrzymany na 6 godzin, co widać w polu **Wstrzymane do**. Nie zalecamy częstszego uruchamiania zadania.

Każda synchronizacja sprawdza dodatkowo 7 dni poprzedzających poprzednią synchronizację, dzięki czemu nie zostaną pominięte transakcje zaksięgowane przez bank z opóźnieniem. Raz zaimportowana transakcja nie jest importowana ponownie, nawet jeśli usuniesz ją w EspoCRM.

## :material-scale-balance: Salda rachunków

Każda synchronizacja aktualizuje również salda rachunku bankowego:

- **Saldo księgowe** obejmuje wyłącznie zaksięgowane transakcje.
- **Saldo dostępne** to kwota, którą można wydać. W zależności od banku może uwzględniać transakcje oczekujące i limit kredytowy.

Pole **Saldo zaktualizowano** pokazuje, kiedy salda zostały pobrane. Nie są to dane w czasie rzeczywistym i mogą się różnić od bieżącego salda w banku.

!!! note
    Nie wszystkie banki udostępniają oba salda. Jeśli po synchronizacji saldo jest puste, bank go nie udostępnia albo zgoda została udzielona, zanim rozszerzenie zaczęło obsługiwać salda. W drugim przypadku kliknij **Połącz bank** na połączeniu bankowym, aby odnowić zgodę.

## :material-form-select: Pola

Danych otrzymanych z banku nie można edytować.

| Pole | Opis |
| --- | --- |
| Tytuł | Krótki opis transakcji. |
| Kierunek | *Przychodząca* dla wpływów, *Wychodząca* dla wydatków. |
| Kwota | Kwota i waluta transakcji. |
| Data księgowania, Data waluty | Daty przekazane przez bank. |
| Kontrahent, IBAN kontrahenta | Druga strona transakcji według danych banku. Jeśli brak numeru IBAN, używany jest krajowy numer rachunku. |
| Konto kontrahenta | Odpowiadające mu konto (Account) w EspoCRM. Można je edytować. |
| Szczegóły płatności | Tytuł przelewu wpisany przez płatnika. |
| Rodzaj transakcji | Nazwa operacji nadana przez bank, np. przelew lub opłata, jeśli jest dostępna. |
| Numer referencyjny, Referencja banku | Dodatkowe identyfikatory, jeśli bank je przekazuje. |

### Konto kontrahenta

To pole łączy transakcję z kontem w EspoCRM. Wystarczy ustawić je raz, a kolejne transakcje z tym samym numerem IBAN zostaną rozpoznane automatycznie. Jeśli w chwili księgowania pole jest puste, zostanie uzupełnione na podstawie opłaconego rekordu.

Gdy konto jest znane, rekordy innych kont nie są sugerowane wyłącznie na podstawie kwoty.

## :material-list-status: Statusy księgowania

| Status | Znaczenie |
| --- | --- |
| Niedopasowana | Nie znaleziono pasującego rekordu. |
| Sugerowana | Znaleziono pasujący rekord, który czeka na Twoje potwierdzenie. |
| Zaksięgowana | Transakcja jest przypisana do jednego lub kilku rekordów. |
| Ignorowana | Transakcja jest pomijana przy automatycznym dopasowaniu. Nadal można ją przypisać ręcznie. |

Dla transakcji, które nie wymagają księgowania, takich jak opłaty bankowe czy przelewy wewnętrzne, wybierz z menu **Ignoruj**.
