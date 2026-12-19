---
title: Faktury – Integracja QuickBooks
description: Synchronizacja faktur między EspoCRM Sales Pack a QuickBooks Online.
authors:
    - dubas s.c.
---

# Faktury

Faktury z Sales Pack są synchronizowane w obu kierunkach.

## :material-download: QuickBooks → EspoCRM

Gdy faktura zostanie utworzona lub zmieniona w QuickBooks, EspoCRM importuje:

- **numer** i **nazwę**: numer faktury z QuickBooks,
- daty, kwoty oraz **saldo faktury**,
- **numer zamówienia** klienta,
- **QuickBooks Invoice Link**, czyli link do wersji online faktury,
- powiązane **konto** i **projekt**,
- **pozycje**, dopasowane do istniejących produktów lub tworzące nowe, zależnie od [konfiguracji](configuration.md),
- **Invoice File**, czyli wersję PDF faktury.

!!! info "Faktury bez numeru"
    QuickBooks może przesłać fakturę, zanim zostanie jej nadany numer. W takim przypadku EspoCRM używa tymczasowego numeru `QB-<id>` i po kilku minutach pobiera fakturę ponownie, aby uzyskać numer docelowy.

### Mapowanie statusów

| Sytuacja w QuickBooks | Status w EspoCRM |
|---|---|
| Faktura unieważniona (void) | Canceled |
| Faktura w pełni opłacona (saldo 0) | Paid |
| Faktura wysłana e-mailem do klienta | Sent |
| W pozostałych przypadkach | Draft |

Faktury o statusie *Canceled* lub *Rejected* w EspoCRM zachowują swój status.

## :material-upload: EspoCRM → QuickBooks

- Nowa faktura utworzona w EspoCRM jest zakładana w QuickBooks wraz z klientem, adresami, terminem płatności, opisem i pozycjami. Jeśli klient nie istnieje jeszcze w QuickBooks, zostaje najpierw utworzony.
- Produkty są łączone z pozycjami (items) QuickBooks, jeśli produkt ma przypisaną pozycję QuickBooks.
- Anulowanie faktury w EspoCRM **unieważnia** ją (void) w QuickBooks.
- Usunięcie faktury w EspoCRM usuwa ją w QuickBooks, ale tylko wtedy, gdy włączona jest opcja **Enable records removal in QuickBooks**.

## :material-gesture-tap-button: Akcje ręczne

- **Fetch invoice from QuickBooks** w menu widoku szczegółów faktury odświeża pojedynczą fakturę.
- **Fetch selected Invoices**, akcja masowa w widoku listy, odświeża wiele faktur jednocześnie.

Użyj tych akcji, gdy potrzebujesz najnowszych danych od razu albo gdy webhook nie dotarł.

## :material-account-cash-outline: Płatności

Płatności przypisane do faktury w QuickBooks są widoczne w panelu **Payment Items** faktury. Zobacz [Płatności](payments.md).
