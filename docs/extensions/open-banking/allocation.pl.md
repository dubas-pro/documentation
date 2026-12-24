---
title: Przypisywanie transakcji – Dubas Open Banking
description: Przypisywanie transakcji bankowych do faktur, rachunków i innych rekordów w EspoCRM, podział płatności, płatności częściowe i płatności Sales Pack.
authors:
    - dubas s.c.
---

# Przypisywanie transakcji

Przypisanie (alokacja) określa, za co zapłacono daną transakcją. Transakcję można przypisać do jednego rekordu lub rozdzielić na kilka rekordów, również różnych typów.

## :material-check-decagram-outline: Potwierdzanie sugerowanego dopasowania

Jeśli transakcja ma status **Sugerowana**, sprawdź pola **Dokument** i **Dopasowano według**. Aby zaakceptować dopasowanie, wybierz **Zaksięguj sugerowane dopasowanie** z menu obok przycisku **Edytuj**. Przypisana zostanie dostępna kwota, nie większa niż kwota do zapłaty.

## :material-hand-pointing-right: Przypisywanie ręczne {#allocating-manually}

1. Otwórz transakcję i kliknij **Przypisz**.
2. Kliknij przycisk typu dokumentu, np. **Faktury**, i wybierz jeden lub kilka rekordów. Jeśli system zasugerował dopasowanie, rekord jest już na liście.
3. Dostosuj kwoty. Domyślnie każdy rekord otrzymuje pozostałą dostępną kwotę, nie większą niż jego kwota do zapłaty.
4. Kliknij **Zaksięguj**.

![Podział transakcji bankowej między fakturę i opłatę](images/allocate.png)

Obowiązują następujące zasady:

- Przypisana kwota nie może przekroczyć kwoty do zapłaty rekordu.
- Suma nie może przekroczyć kwoty transakcji.
- Rekord musi być w tej samej walucie co transakcja.
- Nie trzeba przypisywać całej transakcji. Pozostała część jest widoczna w polu **Kwota nieprzypisana**.

Po zaksięgowaniu wynik jest widoczny w panelu **Alokacje**.

![Zaksięgowana transakcja bankowa wraz z alokacjami](images/booked.png)

!!! note
    Zaksięgowanej transakcji nie można dalej przypisywać. Aby zmienić przypisanie lub wykorzystać pozostałą kwotę, najpierw cofnij przypisanie, a następnie przypisz transakcję ponownie.

## :material-cash-multiple: Płatności częściowe

Jeśli opłacono tylko część kwoty do zapłaty, status rekordu się nie zmienia. Rekord można rozliczyć kolejnymi transakcjami. Gdy nie pozostaje już nic do zapłaty, rekord zostaje oznaczony jako opłacony.

## :material-receipt-text-outline: Płatności Sales Pack {#sales-pack-payments}

Gdy transakcja zostanie przypisana do faktur lub rachunków Sales Pack, w Sales Pack tworzona jest płatność. Transakcje przychodzące można przypisywać do faktur, a wychodzące do rachunków.

Przed pierwszym księgowaniem ustaw **Metodę płatności** na połączeniu bankowym. Metoda musi zezwalać na płatności przychodzące, a jeśli chcesz księgować rachunki – również na wychodzące.

- Wszystkie faktury w jednej transakcji muszą należeć do tego samego klienta, a wszystkie rachunki do tego samego dostawcy.
- Płatność obejmuje kwotę nieprzypisaną, ale nie obejmuje kwot przypisanych do rekordów innych typów.

Przykład: transakcja na kwotę 1050 zostaje podzielona na 1000 dla faktury i 40 dla opłaty. Płatność Sales Pack wynosi 1010, z czego 10 pozostaje nieprzypisane.

## :material-undo: Cofanie przypisania

- **Bez płatności Sales Pack:** wybierz z menu **Cofnij przypisanie**. Rekordy wracają do poprzednich statusów.
- **Z płatnością Sales Pack:** usuń płatność w Sales Pack. Przypisanie zostanie cofnięte automatycznie, łącznie z kwotami przypisanymi do rekordów innych typów. Następnie sprawdź status faktury lub rachunku, ponieważ zarządza nim Sales Pack.

Transakcja otrzymuje wtedy status **Ignorowana**, aby nie została ponownie zaksięgowana automatycznie. Nadal możesz przypisać ją ręcznie.
