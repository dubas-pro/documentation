# Praca offline

## :material-cached: Pamięć podręczna

Ostatnio pobrane listy i rekordy są w lokalnej bazie, zaszyfrowane osobno dla konta. Ekrany najpierw pokazują dane z
pamięci, potem odświeżają je z sieci. Dane z urządzenia mają znacznik „może być nieaktualne" z godziną zapisu. Baner
pokazuje, ile zmian czeka na wysłanie.

## :material-wifi-off: Zapisy offline

Tworzenie, zmiana i usuwanie rekordów oraz wpisy tekstowe w strumieniu wykonane, gdy serwer jest niedostępny, są
od razu zastosowane w pamięci lokalnej i trafiają do kolejki.

- Rekordy utworzone offline dostają tymczasowy identyfikator, który po wysłaniu zastępuje prawdziwy.
- Kolejka jest wysyłana po kolei, gdy pojawi się sieć, także przez zadanie w tle.
- Błędy sieci, serwera i wygasła sesja zatrzymują wysyłanie i ponawiają je później. Odrzucone elementy (uprawnienia,
  walidacja, brak rekordu) dostają status **niepowodzenie**.
- Ustawienia → Dane offline pokazują kolejkę; możesz ponowić lub odrzucić elementy.
- Reguła konfliktów: **ostatni zapis wygrywa** dla każdego pola.

## :material-download-outline: Pobieranie z wyprzedzeniem

Co 6 godzin (domyślnie tylko przez Wi-Fi) aplikacja pobiera 50 najnowszych rekordów modułów z pulpitu, z polami
układów szczegółów i listy. Nigdy nie pobiera załączników, strumienia ani paneli relacji i nie nadpisuje rekordów z
oczekującymi zmianami. Wybieraki przeszukują listę z pamięci, gdy jesteś offline.

## :material-wifi-off: Baza wiedzy offline

Jeśli możesz czytać artykuły Bazy wiedzy, **Ustawienia → Dane offline** oferują **Bazę wiedzy offline**. Gdy jest włączona, aplikacja trzyma na urządzeniu **opublikowane** artykuły razem z ich tekstem, więc możesz je czytać bez połączenia, np. u klienta bez zasięgu.

- Domyślnie zapisywane są **wszystkie kategorie**. Wyłącz **Wszystkie kategorie** i zaznacz tylko te, których potrzebujesz.
- Wybór jest **osobny dla konta** i zależy od uprawnień: dostajesz tylko kategorie i artykuły, które możesz czytać.
- Artykuły odświeżają się razem z pozostałymi danymi offline (co kilka godzin, domyślnie tylko przez Wi-Fi) oraz przyciskiem **Synchronizuj teraz**.
- Zapisywany jest tylko tekst. Załączniki i obrazy w artykułach nie są pobierane, a zapisana kopia jest szyfrowana tak jak reszta danych offline.
- Przechowywanych jest do 1000 artykułów. Opcja wymaga włączonego głównego przełącznika offline.

## :material-playlist-check: Wymaga połączenia

Wyszukiwarka globalna, logowanie, zmiana języka, załączniki, edycja i usuwanie wpisów strumienia, akcje czasu pracy,
odświeżanie metadanych, akcje masowe i drukowanie PDF.
