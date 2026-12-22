---
title: Dubas Booking dla EspoCRM
description: Publiczne strony rezerwacji dla EspoCRM – klient wybiera termin z rzeczywistej dostępności Twojego zespołu, a w CRM powstaje połączenie lub spotkanie.
authors:
    - dubas s.c.
---

# Dubas Booking dla EspoCRM

!!! tip "Zakup, cena i demo"
    [Dubas Booking w dubas.pro](https://dubas.pro/product/booking-extension/?ref=docs) · Wymaga EspoCRM 8.0+

## :material-information-outline: Informacje ogólne

**Dubas Booking** dodaje do EspoCRM publiczne strony rezerwacji. Klient otwiera link lub formularz osadzony na Twojej stronie, wybiera termin z rzeczywistej dostępności zespołu i wypełnia krótki formularz. W CRM powstaje wtedy **połączenie (Call)** lub **spotkanie (Meeting)** powiązane z właściwym Kontaktem lub Potencjalnym klientem (Lead). Później klient może przełożyć lub odwołać rezerwację za pomocą bezpiecznego linku z wiadomości e-mail.

## :material-star-outline: Funkcjonalności

- **Strona rezerwacji** – responsywna strona, która działa zarówno w wąskim panelu bocznym, jak i na pełnym ekranie. Obsługuje strefy czasowe, format 12h/24h, jasny i ciemny motyw, Twoje kolory oraz teksty po polsku lub angielsku.
- **Rzeczywista dostępność** – wolne terminy wynikają z godzin pracy w EspoCRM, wydarzeń w kalendarzu EspoCRM oraz Twoich kalendarzy Google, Outlook lub iCloud.
- **Rekordy w CRM** – każda rezerwacja tworzy połączenie lub spotkanie, a klient jest powiązany jako Kontakt lub Potencjalny klient.
- **Samoobsługa klienta** – klient przekłada lub odwołuje rezerwację bez logowania.
- **E-maile i zaproszenia** – własne szablony e-mail z przyciskami przełożenia i odwołania oraz automatyczne zaproszenia kalendarzowe `.ics`.
- **Automatyzacja** – Workflows, BPM i webhooki reagują na nowe, przełożone i odwołane rezerwacje, a funkcja formuły wyszukuje najbliższy wolny termin.
- **Linki zgodne z Cal.com** – dotychczasowe linki Cal.com działają dalej po przejściu na rozszerzenie.

## :material-playlist-check: Wymagania

- EspoCRM w wersji **8.0** lub wyższej.
- PHP **8.1** lub wyższy.
- Działający cron EspoCRM.
- Włączona integracja **Jwt** w EspoCRM (służy do podpisywania linków wysyłanych klientom).

## :material-book-open-variant: Pojęcia

| Pojęcie | Znaczenie |
|---|---|
| **Booking Type** | Typ rezerwacji – *co* można zarezerwować: czas trwania, kto obsługuje, zatwierdzanie, dostępne godziny. Na przykład „Konsultacja, 30 min”. |
| **Booking Form** | Formularz rezerwacji – *jak* jest to prezentowane: teksty, pola, kolory, zgody. Jeden formularz może oferować kilka typów rezerwacji. |
| **Calendar Source** | Źródło kalendarza – zewnętrzny kalendarz użytkownika (Google, Outlook, iCloud), którego zajęte godziny blokują terminy. |
| **Booking** | Rezerwacja – połączenie lub spotkanie tworzone w EspoCRM, gdy klient dokona rezerwacji. |

Klient może rezerwować w trzech trybach:

- **Termin** – dokładna godzina. Rezerwacja blokuje kalendarz.
- **Jak najszybciej** – klient podaje dzień i przedział godzin, w którym czeka na kontakt zwrotny. Rezerwacja ma status *Pending*.
- **Jak najszybciej – dziś** – to samo, ale tylko na dzisiaj.

## :material-rocket-launch-outline: Od czego zacząć

1. [Zainstaluj rozszerzenie i utwórz pierwszą stronę rezerwacji](installation.md).
2. [Podłącz kalendarze](calendar-sources.md).
3. [Umieść formularz na swojej stronie](website-and-links.md).
4. [Wysyłaj e-maile z potwierdzeniem](emails.md).

!!! tip "Zakup, cena i demo"
    [Dubas Booking w dubas.pro](https://dubas.pro/product/booking-extension/?ref=docs) · Wymaga EspoCRM 8.0+
