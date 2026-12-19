---
title: Połączenie z QuickBooks
description: Jak utworzyć klucze API QuickBooks i autoryzować dostęp EspoCRM do firmy w QuickBooks Online.
authors:
    - dubas s.c.
---

# Połączenie z QuickBooks

Połączenie konfiguruje się w trzech krokach. Najpierw tworzysz aplikację w portalu Intuit Developer. Następnie administrator wprowadza jej klucze API w EspoCRM. Na końcu użytkownik autoryzuje dostęp do firmy w QuickBooks.

## :material-key-outline: Krok 1 – Utwórz aplikację w portalu Intuit Developer

1. Zaloguj się do [portalu Intuit Developer](https://developer.intuit.com/app/developer/myapps).
2. Kliknij **Create an app** i wybierz **QuickBooks Online and Payments**.
3. Wpisz nazwę aplikacji i zaznacz zakres **Accounting**.
4. Otwórz **Keys and credentials** dla wybranego środowiska (**Development** dla firmy testowej, **Production** dla firmy produkcyjnej).
5. Dodaj adres przekierowania (Redirect URI) swojego EspoCRM:

    ```
    https://your-crm.example.com/oauth-callback.php
    ```

6. Skopiuj **Client ID** oraz **Client Secret**.

!!! warning "Klucze produkcyjne"
    Przed wydaniem kluczy produkcyjnych Intuit wymaga wypełnienia kwestionariusza oceny aplikacji (app assessment questionnaire).

## :material-cog-outline: Krok 2 – Wprowadź klucze w EspoCRM

1. Przejdź do **Administracja > Integracje > QuickBooks**.
2. Włącz integrację.
3. Wklej **Client ID** oraz **Client Secret**.
4. Wybierz **Environment**. Musi odpowiadać środowisku, z którego pochodzą klucze.
5. Wklej **Webhook Verifier Token**. Zobacz [Webhooki](webhooks.md).
6. Zapisz.

## :material-account-key-outline: Krok 3 – Autoryzuj dostęp

1. Kliknij menu użytkownika i otwórz **Konta zewnętrzne**.
2. Wybierz **QuickBooks**, włącz integrację i kliknij **Połącz**.
3. Zaloguj się do Intuit i wybierz firmę QuickBooks, którą chcesz podłączyć.
4. Po powrocie do EspoCRM upewnij się, że firma jest wybrana (**Realm ID**). Nazwa podłączonej firmy jest widoczna w EspoCRM.

Token dostępu jest odświeżany automatycznie. Jeśli autoryzacja zostanie cofnięta w QuickBooks lub wygaśnie, powtórz krok 3.

!!! tip "Wskazówka"
    Do połączenia z QuickBooks użyj dedykowanego użytkownika technicznego lub administratora. Dzięki temu synchronizacja w tle nie zależy od konta pojedynczego pracownika.
