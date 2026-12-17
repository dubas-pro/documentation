# Powiadomienia

## :material-cellphone: W aplikacji

Dzwonek na każdym górnym pasku pokazuje liczbę nieprzeczytanych. Gdy aplikacja jest widoczna, licznik jest odpytywany
z interwałem z ustawień EspoCRM (co najmniej co 30 sekund).

Lista rozumie przypisania, wpisy, wzmianki, zmiany statusu, reakcje, otrzymane e-maile i komunikaty systemowe.
Powiadomienia rozpoznawane są po danych, nie tylko po typie, więc własne i e-mailowe czytają się poprawnie. Dotknij
powiadomienia, aby otworzyć rekord. **Oznacz wszystkie jako przeczytane** jest na górnym pasku.

### Powiadomienia grupowe

Jeśli w EspoCRM włączysz „grupowanie powiadomień", grupa pokazuje się jako jeden wiersz (np. „3 nowe wiadomości
e-mail"). Dotknij go, aby rozwinąć powiadomienia w grupie; każde otwiera swój rekord.

## :material-android: Powiadomienia Androida

Zadanie w tle sprawdza **każde** zalogowane konto mniej więcej co 15 minut, także gdy aplikacja jest zamknięta, i
wysyła jedno powiadomienie Androida na konto, gdy rośnie liczba nieprzeczytanych.

- Prywatne na ekranie blokady; przy kilku kontach powiadomienie podaje nazwę konta i jego kolor.
- Ustawienia → Powiadomienia: włącznik główny, **ukryj treść** (tylko tekst ogólny), przełącznik dla każdego konta i
  przycisk **powiadomienie testowe**. Android 13 i nowszy prosi o uprawnienie do powiadomień.
- Powiadomienia nigdy nie zawierają treści rekordów, tylko liczbę i nazwę konta.
- Zadanie jest planowane ponownie po restarcie telefonu.

!!! note
    Natychmiastowe dostarczanie wymagałoby stałej usługi na pierwszym planie. Aplikacja świadomie używa zadania co 15
    minut.
