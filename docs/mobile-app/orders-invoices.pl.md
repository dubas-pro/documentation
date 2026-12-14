# Zlecenia i faktury

Dla modułów z dodatku sprzedażowego (Zlecenia sprzedaży, Faktury, Faktury zakupu i podobne).

- **Pozycje**: każda pokazuje nazwę, ilość × cenę jednostkową, rabat i kwotę wiersza w jej walucie,
  posortowane według kolejności. Aplikacja rozpoznaje je po kształcie danych: tablica obiektów z nazwą i ceną lub
  kwotą.
- **Podsumowanie podatku**: wiersz na kod podatkowy z podstawą i kwotą podatku.
- Sumy, takie jak kwota i suma końcowa, pokazują się, gdy są w układzie szczegółów modułu.

!!! note
    Pozycje są na razie tylko do odczytu; formularz edycji ich nie zmienia.
