---
title: Projekty – Integracja QuickBooks
description: Śledzenie projektów QuickBooks wraz z ich fakturami i płatnościami w EspoCRM.
authors:
    - dubas s.c.
---

# Projekty QuickBooks

**Projekt** w EspoCRM gromadzi wszystko, co należy do jednego projektu w QuickBooks: faktury, płatności i klienta.

!!! info
    QuickBooks nie pozwala tworzyć projektów przez API. Dlatego projekty należy utworzyć w QuickBooks, a następnie zarejestrować w EspoCRM.

## :material-plus-circle-outline: Rejestracja projektu

1. Utwórz projekt w QuickBooks.
2. Otwórz go i skopiuj jego ID z paska adresu:

    ```
    https://qbo.intuit.com/app/projects/projectdetails?id=XXXXXXXXX
    ```

    `XXXXXXXXX` to ID projektu.

3. W EspoCRM otwórz **Projects** i kliknij **Create Project**.
4. Wpisz **Project Id** i zapisz.

Po chwili, od kilku sekund do kilku minut, EspoCRM:

- odnajduje klienta projektu i łączy **konto**,
- importuje i łączy **faktury** projektu,
- importuje i łączy **płatności** projektu.

Nowe faktury utworzone w QuickBooks dla projektu są z nim łączone automatycznie. Faktura, która ma projekt, ale nie ma konta, otrzymuje konto projektu.

## :material-refresh: Odświeżanie

Użyj akcji **Fetch Project details from QuickBooks** w menu widoku szczegółów projektu, aby w dowolnym momencie pobrać najnowsze dane.
