---
title: Rozwiązywanie problemów – Integracja QuickBooks
description: Najczęstsze problemy z integracją QuickBooks i sposoby ich rozwiązania.
authors:
    - dubas s.c.
---

# Rozwiązywanie problemów

## :material-sync-alert: Zmiany z QuickBooks nie pojawiają się w EspoCRM

1. Sprawdź, czy działa cron (**Administracja > Zaplanowane zadania**, czasy ostatniego uruchomienia są aktualne).
2. Otwórz **Administracja > QuickBooks Webhooks**:
    - **brak jakichkolwiek zdarzeń**: sprawdź adres endpointu w portalu Intuit Developer i upewnij się, że EspoCRM jest dostępny z internetu przez HTTPS,
    - zdarzenia ze statusem **Failed**: otwórz zdarzenie, aby zobaczyć komunikat błędu,
    - zdarzenia zatrzymane w statusie **Created**: kolejka zadań nie działa.
3. Upewnij się, że **Webhook Verifier Token** w EspoCRM jest zgodny z tokenem w portalu Intuit Developer. Błędny token powoduje odrzucanie webhooków.
4. Użyj ręcznej akcji **Fetch from QuickBooks** na rekordzie.

## :material-numeric: Numer faktury w EspoCRM zaczyna się od `QB-`

W momencie importu faktura nie miała jeszcze numeru w QuickBooks. EspoCRM automatycznie pobierze ją ponownie po kilku minutach. Możesz też użyć akcji **Fetch invoice from QuickBooks**.

## :material-lock-alert-outline: „Not connected” lub błędy autoryzacji

Autoryzacja mogła wygasnąć lub zostać cofnięta. Połącz się ponownie w **Konta zewnętrzne > QuickBooks**. Upewnij się, że **Environment** odpowiada używanym kluczom (Development lub Production).

## :material-cart-remove: Nie można zwolnić zamówienia zakupu

Każda pozycja musi mieć produkt powiązany z pozycją (item) QuickBooks, a zamówienie musi mieć przypisanego dostawcę. Komunikat błędu wskazuje brakujący element.

## :material-package-variant-remove: Pozycje faktur nie mają produktów

Ustaw opcję **How to manage products from QuickBooks** na *Create new products* albo utwórz produkty w EspoCRM przed importem. Zobacz [Konfiguracja](configuration.md).

## :material-lifebuoy: Nadal masz problem?

Napisz do nas na adres **contact@dubas.pro**. Podaj wersję EspoCRM, wersję rozszerzenia oraz, jeśli to możliwe, komunikat błędu z logu webhooków.
