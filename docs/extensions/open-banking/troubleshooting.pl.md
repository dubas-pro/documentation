---
title: Rozwiązywanie problemów – Dubas Open Banking
description: Rozwiązania typowych problemów z Dubas Open Banking: konfiguracja Enable Banking, autoryzacja w banku, brakujące transakcje, limity zapytań i błędy księgowania.
authors:
    - dubas s.c.
---

# Rozwiązywanie problemów

Zacznij od sprawdzenia pola **Ostatni błąd** na połączeniu bankowym. Więcej szczegółów może być dostępnych w **Administracja → Log**.

## :material-connection: Konfiguracja i łączenie

### Nie udało się odczytać klucza prywatnego

Skopiuj całą zawartość pliku `.pem`, łącznie z wierszami `BEGIN` i `END`. Nie wklejaj nazwy pliku, identyfikatora aplikacji ani certyfikatu.

### Enable Banking nie akceptuje adresu przekierowania

Użyj adresu kończącego się na `/api/v1/OpenBanking/callback`. Nie może on zawierać znaku zapytania ani parametrów.

### Autoryzacja kończy się błędem po powrocie z banku

- Porównaj **Adres przekierowania** w rekordzie aplikacji Enable Banking z adresem zarejestrowanym w Enable Banking. Muszą być identyczne, łącznie z `http` lub `https` i numerem portu.
- Zakończ autoryzację w ciągu godziny, jako ten sam użytkownik EspoCRM, który ją rozpoczął.
- Ponownie kliknij **Połącz bank**. Każdej próby autoryzacji można użyć tylko raz.
- Błędy takie jak `server_error` pochodzą od banku lub Enable Banking. Spróbuj ponownie później. W sandboxie korzystaj z banku testowego *Mock ASPSP*, ponieważ środowiska testowe prawdziwych banków mogą być niedostępne.

### Bank nie zwrócił żadnych rachunków

W trybie ograniczonym najpierw powiąż swoje rachunki z aplikacją w panelu Enable Banking. Następnie ponownie kliknij **Połącz bank**.

### Mojego banku nie ma na liście

Sprawdź kraj i rodzaj rachunku, a następnie poszukaj banku na [liście obsługiwanych banków](supported-banks.md#checking-your-bank). Niektóre banki obsługują tylko rachunki firmowe albo tylko osobiste. W sandboxie dostępne są wyłącznie banki testowe.

## :material-bank-transfer: Transakcje

### Brak nowych transakcji

1. Sprawdź, czy połączenie ma status **Aktywne**. Jeśli ma status **Wygasłe**, kliknij **Połącz bank**, aby odnowić zgodę.
2. Sprawdź pola **Ostatnia synchronizacja** i **Ostatni błąd**.
3. Sprawdź, czy zadanie *Sync Open Banking Transactions* jest aktywne w **Administracja → Zaplanowane zadania** i czy działa cron.
4. Sprawdź w banku, czy transakcja została już zaksięgowana. Transakcje oczekujące nie są importowane.

### Osiągnięto limit zapytań banku

Bank ogranicza liczbę zapytań dziennie. Import zostanie wznowiony automatycznie po czasie widocznym w polu **Wstrzymane do** na rachunku bankowym.

### Transakcja nie została dopasowana

- Rekord musi być otwarty, mieć kwotę do zapłaty i być w tej samej walucie.
- W przypadku własnych typów encji sprawdź ustawienia [typu dokumentu](document-types.md), zwłaszcza **Statusy otwarte** i **Transakcje**.
- Jeśli pasuje kilka rekordów, transakcja pozostaje do [ręcznego przypisania](allocation.md#allocating-manually).

## :material-alert-circle-outline: Błędy księgowania

| Komunikat | Rozwiązanie |
| --- | --- |
| Najpierw ustaw metodę płatności w połączeniu bankowym. | Wybierz **Metodę płatności** na połączeniu bankowym. |
| Brak dostępnych typów dokumentów. | Zainstaluj Sales Pack lub dodaj [typ dokumentu](document-types.md). Sprawdź też swoje uprawnienia do rekordów. |
| Waluta dokumentu różni się od waluty transakcji. | Transakcje można przypisywać tylko do rekordów w tej samej walucie. |
| Dokument nie ma kwoty do zapłaty. | Rekord został już opłacony lub jego status nie należy do statusów otwartych. |
| Wszystkie faktury muszą należeć do tego samego klienta lub dostawcy. | Przypisz transakcję do faktur tylko jednego klienta. |
| Usuń płatność w Sales Pack. | Usuń powiązaną płatność. Przypisanie zostanie cofnięte automatycznie. |
