---
title: Webhooki – Integracja QuickBooks
description: Odbieranie zmian z QuickBooks Online w EspoCRM w czasie rzeczywistym.
authors:
    - dubas s.c.
---

# Webhooki

Webhooki pozwalają QuickBooks powiadamiać EspoCRM o zmianach natychmiast po ich wprowadzeniu. Bez webhooków zmiany z QuickBooks trafiają do EspoCRM wyłącznie przez akcje ręczne i zadanie zaplanowane.

## :material-webhook: Konfiguracja

1. W [portalu Intuit Developer](https://developer.intuit.com/app/developer/myapps) otwórz swoją aplikację i przejdź do sekcji **Webhooks** dla wybranego środowiska.
2. Wpisz adres endpointu:

    ```
    https://your-crm.example.com/api/v1/QuickBooks/webhook
    ```

3. Zaznacz zdarzenia **Customer**, **Employee**, **Vendor**, **Invoice**, **Payment** i **PurchaseOrder** dla wszystkich operacji.
4. Zapisz, a następnie skopiuj **Verifier Token**.
5. W EspoCRM przejdź do **Administracja > Integracje > QuickBooks**, wklej token w pole **Webhook Verifier Token** i zapisz.

!!! danger "Zawsze ustawiaj Verifier Token"
    Gdy token jest ustawiony, EspoCRM przyjmuje wyłącznie webhooki podpisane przez QuickBooks i odrzuca wszystkie inne żądania. Bez tokenu webhooki są przyjmowane bez weryfikacji, a w logu zapisywane jest ostrzeżenie.

## :material-format-list-checks: Obsługiwane zdarzenia

| Encja QuickBooks | Operacje |
|---|---|
| Invoice | Create, Update, Delete, Void, Emailed |
| Purchase Order | Create, Update, Delete, Emailed |
| Customer | Create, Update, Delete |
| Payment | Create, Update, Delete |
| Employee | Create, Update, Delete |
| Vendor | Create, Update, Delete |

Pozostałe zdarzenia są odbierane, zapisywane w logu i oznaczane jako *Skipped*.

## :material-timer-sand: Przetwarzanie

- Zdarzenia są przetwarzane w tle przez kolejkę zadań EspoCRM, dlatego cron musi działać.
- Zdarzenia Create i Update są przetwarzane z krótkim opóźnieniem, około jednej minuty. Kilka powiadomień dotyczących tego samego rekordu jest scalanych w jedno. Dzięki temu EspoCRM importuje ostateczną wersję dokumentu, a nie stany pośrednie z czasu, gdy jest on jeszcze edytowany w QuickBooks.
- Każdy import zawsze zapisuje pełny, aktualny stan rekordu z QuickBooks.

## :material-clipboard-list-outline: Log webhooków

Wszystkie odebrane webhooki można przejrzeć w **Administracja > QuickBooks Webhooks**. Każde zdarzenie ma status:

| Status | Znaczenie |
|---|---|
| **Created** | Odebrane i oczekuje w kolejce. |
| **Processing** | W trakcie przetwarzania. |
| **Success** | Przetworzone pomyślnie. |
| **Skipped** | Nieobsługiwane lub scalone z innym zdarzeniem dla tego samego rekordu. |
| **Failed** | Przetwarzanie nie powiodło się. Komunikat błędu jest zapisany w zdarzeniu. |

Każde zdarzenie jest powiązane z odpowiednim rekordem EspoCRM, o ile udało się go odnaleźć.
