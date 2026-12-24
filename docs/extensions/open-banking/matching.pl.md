---
title: Automatyczne dopasowanie – Dubas Open Banking
description: Jak Dubas Open Banking dopasowuje transakcje bankowe do faktur według numeru dokumentu, kontrahenta i kwoty oraz jak włączyć automatyczne księgowanie.
authors:
    - dubas s.c.
---

# Automatyczne dopasowanie

Po każdej synchronizacji transakcje o statusie *Niedopasowana* lub *Sugerowana* są porównywane z otwartymi rekordami. Transakcje z ostatnich 90 dni są sprawdzane wielokrotnie, więc można dopasować również rekord utworzony już po otrzymaniu płatności.

## :material-format-list-checks: Reguły dopasowania

| Warunek | Dopasowano według | Wynik |
| --- | --- | --- |
| Numer występuje w szczegółach płatności, a kwota jest równa kwocie do zapłaty | Numer dokumentu | Zaksięgowana automatycznie, jeśli ta opcja jest włączona. W przeciwnym razie sugerowana. |
| Numer występuje w szczegółach płatności, ale kwota jest inna | Numer dokumentu | Sugerowana |
| Brak numeru, ale dokładnie jeden rekord tego samego konta ma taką samą kwotę do zapłaty | Konto i kwota | Sugerowana |
| Brak numeru i konto jest nieznane, ale dokładnie jeden rekord ma taką samą kwotę do zapłaty | Tylko kwota | Sugerowana |
| Kilka możliwych rekordów | – | Pozostawiona do ręcznego przypisania |

Separatory w numerach są pomijane. Na przykład `FV/12/2026` zostanie rozpoznany również jako `FV 12 2026` lub `fv-12-2026`. W przypadku rachunków Sales Pack używane jest pole **Referencja**, które zawiera numer dokumentu dostawcy.

!!! tip
    Stosuj numery z prefiksem, np. `CH-1042`. Numery krótsze niż 4 litery i cyfry nigdy nie są księgowane automatycznie, ponieważ mogą przypadkowo pojawić się w tytule przelewu.

## :material-robot-outline: Automatyczne księgowanie

Automatyczne księgowanie jest domyślnie wyłączone. Możesz je włączyć na połączeniu bankowym, osobno dla każdego kierunku:

- **Księguj przychodzące automatycznie**
- **Księguj wychodzące automatycznie**

Księgowane są wyłącznie dokładne dopasowania: numer został znaleziony, a kwota jest równa kwocie do zapłaty. Dopasowanie oparte tylko na kwocie zawsze wymaga potwierdzenia.

Jeśli automatyczne księgowanie się nie powiedzie, transakcja pozostaje *Sugerowana*, a przyczyna jest widoczna w polu **Błąd księgowania**.

Zalecamy, aby przez pewien czas pracować z sugestiami, zanim włączysz automatyczne księgowanie.
