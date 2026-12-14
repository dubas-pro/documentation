# Praca offline

## Pamięć podręczna

Ostatnio pobrane listy i rekordy są w lokalnej bazie, zaszyfrowane osobno dla konta. Ekrany najpierw pokazują dane z
pamięci, potem odświeżają je z sieci. Dane z urządzenia mają znacznik „może być nieaktualne" z godziną zapisu. Baner
pokazuje, ile zmian czeka na wysłanie.

## Zapisy offline

Tworzenie, zmiana i usuwanie rekordów oraz wpisy tekstowe w strumieniu wykonane, gdy serwer jest niedostępny, są
od razu zastosowane w pamięci lokalnej i trafiają do kolejki.

- Rekordy utworzone offline dostają tymczasowy identyfikator, który po wysłaniu zastępuje prawdziwy.
- Kolejka jest wysyłana po kolei, gdy pojawi się sieć, także przez zadanie w tle.
- Błędy sieci, serwera i wygasła sesja zatrzymują wysyłanie i ponawiają je później. Odrzucone elementy (uprawnienia,
  walidacja, brak rekordu) dostają status **niepowodzenie**.
- Ustawienia → Dane offline pokazują kolejkę; możesz ponowić lub odrzucić elementy.
- Reguła konfliktów: **ostatni zapis wygrywa** dla każdego pola.

## Pobieranie z wyprzedzeniem

Co 6 godzin (domyślnie tylko przez Wi-Fi) aplikacja pobiera 50 najnowszych rekordów modułów z pulpitu, z polami
układów szczegółów i listy. Nigdy nie pobiera załączników, strumienia ani paneli relacji i nie nadpisuje rekordów z
oczekującymi zmianami. Wybieraki przeszukują listę z pamięci, gdy jesteś offline.

## Wymaga połączenia

Wyszukiwarka globalna, logowanie, zmiana języka, załączniki, edycja i usuwanie wpisów strumienia, akcje czasu pracy,
odświeżanie metadanych, akcje masowe i drukowanie PDF.
