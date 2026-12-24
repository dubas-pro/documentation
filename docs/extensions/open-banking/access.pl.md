---
title: Dostęp i bezpieczeństwo – Dubas Open Banking
description: Konfiguracja uprawnień do transakcji bankowych w EspoCRM oraz sposób, w jaki Dubas Open Banking chroni dane logowania, klucze prywatne i dane finansowe.
authors:
    - dubas s.c.
---

# Dostęp i bezpieczeństwo

## :material-account-key-outline: Role

Administratorzy mają pełny dostęp. Dla pozostałych użytkowników uprawnienia ustawia się w **Administracja → Role**.

| Czynność | Wymagane uprawnienia |
| --- | --- |
| Przeglądanie transakcji | *Odczyt* Transakcji bankowych i Rachunków bankowych |
| Przeglądanie alokacji | *Odczyt* Alokacji transakcji |
| Przypisywanie transakcji i cofanie przypisań | *Edycja* Transakcji bankowych oraz opłacanych rekordów |
| Księgowanie faktur i rachunków Sales Pack | Dodatkowo *tworzenie* Płatności |
| Synchronizacja, łączenie i rozłączanie banku | *Edycja* Połączeń bankowych |

Aplikacje Enable Banking i Typy dokumentów są dostępne wyłącznie dla administratorów. Zalecamy, aby połączenia bankowe również tworzyli administratorzy.

!!! warning
    Dostępu do transakcji bankowych nie można ograniczyć do wybranych rachunków. Użytkownik z uprawnieniem *odczytu* widzi transakcje wszystkich połączonych rachunków bankowych.

## :material-shield-lock-outline: Bezpieczeństwo

- Rozszerzenie może jedynie odczytywać informacje o rachunku. Nie może realizować płatności.
- Logujesz się na stronie swojego banku lub Enable Banking. Dane logowania do banku nigdy nie są wpisywane ani przechowywane w EspoCRM.
- Klucz prywatny jest przechowywany w postaci zaszyfrowanej i nie jest dostępny przez API.
- Każda firma korzysta z własnej aplikacji Enable Banking. Dane trafiają bezpośrednio z Enable Banking do Twojego EspoCRM.
- Dostęp możesz w każdej chwili zakończyć przyciskiem **Rozłącz** lub w swoim banku, jeśli udostępnia on listę udzielonych zgód.

Zaimportowane transakcje zawierają dane osobowe i finansowe. Nadawaj dostęp tylko użytkownikom, którzy go potrzebują, i uwzględnij te dane w dokumentacji RODO (np. w rejestrze czynności przetwarzania).
