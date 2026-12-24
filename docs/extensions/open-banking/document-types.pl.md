---
title: Typy dokumentów – Dubas Open Banking
description: Przypisywanie transakcji bankowych do dowolnych encji EspoCRM, np. opłat, subskrypcji lub zamówień, przez konfigurację typów dokumentów w Dubas Open Banking.
authors:
    - dubas s.c.
---

# Typy dokumentów

Faktury i rachunki Sales Pack są obsługiwane bez dodatkowej konfiguracji. Aby przypisywać transakcje do innych rekordów, np. opłat, subskrypcji lub zamówień, administrator musi dodać odpowiedni typ encji.

## :material-database-cog-outline: Przygotowanie typu encji

Typ encji musi mieć pole typu **Waluta** (Currency) z łączną kwotą do zapłaty. Poniższe pola są opcjonalne, ale zalecane:

| Pole | Typ | Przeznaczenie |
| --- | --- | --- |
| Numer | Varchar, Number, Auto-increment lub Integer | Wyszukiwanie rekordu w szczegółach płatności. Wymagane do automatycznego księgowania. |
| Konto | Powiązanie z Kontem (Account) | Lepsze dopasowanie według kwoty. |
| Status | Enum | Pomijanie rekordów, które nie powinny być opłacane, i oznaczanie opłaconych. |

Pola można dodać w **Administracja → Menedżer encji**.

## :material-plus-box-outline: Dodawanie typu dokumentu

1. Przejdź do **Administracja → Typy dokumentów** i kliknij **Utwórz typ dokumentu**.
2. Wybierz **Typ encji**. Na liście są tylko typy encji z polem walutowym.
3. W polu **Transakcje** określ, czy rekordy są opłacane transakcjami przychodzącymi, wychodzącymi, czy obydwoma rodzajami.
4. Wybierz pola i statusy opisane poniżej.
5. Zapisz rekord.

![Typ dokumentu skonfigurowany dla opłat](images/document-type.png)

| Ustawienie | Opis |
| --- | --- |
| Pole kwoty | Łączna kwota do zapłaty. |
| Pole numeru | Numer wyszukiwany w szczegółach płatności. |
| Pole konta | Powiązanie z kontem, które płaci lub otrzymuje płatność. |
| Pole statusu | Status rekordu. |
| Statusy otwarte | Opłacać można tylko rekordy z tymi statusami. Jeśli puste – wszystkie rekordy z wyjątkiem opłaconych. |
| Status opłacony | Ustawiany po opłaceniu całej kwoty. |

Każdy typ encji można dodać tylko raz. Aby przestać go używać, odznacz pole **Aktywny**.

## :material-calculator-variant-outline: Jak obliczana jest kwota do zapłaty

Kwota do zapłaty to wartość pola kwoty pomniejszona o wszystkie przypisania transakcji bankowych. Rozszerzenie nie zna płatności zarejestrowanych w inny sposób, np. gotówkowych. W takim przypadku zmień status rekordu na status opłacony, aby przestał być sugerowany.
