---
title: Typy rezerwacji – Dubas Booking
description: Określ, co można zarezerwować – czas trwania, dostępność, zatwierdzanie, przydzielanie i sposoby kontaktu.
authors:
    - dubas s.c.
---

# Typy rezerwacji

Typ rezerwacji określa, *co* można zarezerwować, na przykład „Konsultacja, 30 min”. Typy tworzysz w **Booking Types**.

## :material-cog-outline: Ogólne

| Pole | Opis |
|---|---|
| Name, Description, Color | Wyświetlane na stronie rezerwacji. |
| Code | Używany w linkach, np. `consultation`. Małe litery, cyfry, `-` i `_`. |
| Public link | Bezpośredni link do tego typu (tylko do odczytu). |
| Active | Nieaktywne typy nigdy nie są oferowane. |
| List order | Kolejność typów na stronie rezerwacji. |
| Available without a form | **Włączone**: typ można zarezerwować przez jego własny publiczny link. **Wyłączone**: typ *prywatny*, oferowany tylko przez formularze, które go wymieniają – przydatne dla wybranych klientów. |

## :material-clock-outline: Czas trwania i dostępność

| Pole | Opis |
|---|---|
| Duration (min) | Domyślna długość. |
| Durations to choose from | Pozwala klientowi wybrać długość, np. 30 lub 60 minut. |
| Minimum notice (h) | Z jakim wyprzedzeniem trzeba dokonać rezerwacji. |
| Earliest start | Dodatkowe dolne ograniczenie, np. `tomorrow` lub `nbd` (następny dzień roboczy). |
| Book ahead (days) | Na ile dni naprzód oferowane są terminy. |
| Buffer before / after (min) | Wolny czas wymagany przed każdą rezerwacją i po niej. |
| Booking hours | Zawęża godziny pracy tylko dla tego typu (zobacz poniżej). |

### Godziny rezerwacji { #booking-hours }

Domyślnie typ jest dostępny w godzinach pracy swoich użytkowników. Pole **Booking hours** dodatkowo je ogranicza – jedna reguła w wierszu:

```
mon 10:00-13:00
tue-fri 10:00-12:00, 14:00-16:00
sat, sun off
2026-12-24 off
```

Dni zapisujesz jako `mon`…`sun`, zakresy (`mon-fri`) lub `weekdays`, `weekend`, `daily`. Konkretne daty mają format `YYYY-MM-DD`. Reguły tylko zawężają godziny pracy – nigdy ich nie rozszerzają.

## :material-account-check-outline: Zatwierdzanie i przydzielanie

| Pole | Opis |
|---|---|
| Approval | **Automatic** – rezerwacja od razu ma status *Planned*. **Manual** – pozostaje w statusie *Pending* do czasu zatwierdzenia w CRM. |
| User assignment | **One at random** – termin jest oferowany, gdy *którykolwiek* użytkownik jest wolny, a rezerwację otrzymuje jeden z nich. **All attend** – termin jest oferowany tylko wtedy, gdy *wszyscy* są wolni. |
| Available users | Kto może otrzymywać rezerwacje tego typu. |
| Created record | **Call** (domyślnie) lub **Meeting**. Skontaktuj się z nami, jeśli potrzebujesz rezerwacji we własnej encji wydarzeń. |
| Call name format | Nazwa tworzonego rekordu, np. `{type} – {lastName}`. |
| Location / link | Np. stały link do Teams lub adres biura – dołączany do e-maili i zaproszeń. |

## :material-form-select: Opcje formularza

| Pole | Opis |
|---|---|
| Allowed contact methods | **Phone call**, **Microsoft Teams**, **In person**. Przy jednym sposobie kontaktu klient nie jest o niego pytany. |
| Type (what it is about) | Opcje listy „What is it about”. Edytujesz je w **Menedżer encji → Booking Type → pole `reasons`**. |
| "As soon as possible" | Pozwala klientowi poprosić o kontakt zwrotny w wybranym przedziale czasu. |
| "As soon as possible – today" | To samo, ale tylko na dzisiaj. |
| Guests | Klient może dodać innych uczestników (tylko Microsoft Teams). |

## :material-stethoscope: Diagnostyka dostępności

Administratorzy mogą otworzyć **Availability diagnostics** z menu typu rezerwacji. Dla wybranego dnia narzędzie pokazuje użytkowników, ich godziny pracy, zajęte godziny z każdego kalendarza oraz ostatecznie oferowane terminy. Zacznij od niego zawsze, gdy brakuje terminów lub pojawiają się nieoczekiwane.
