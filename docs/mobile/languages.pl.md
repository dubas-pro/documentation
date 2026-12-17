# Języki

Aplikacja nie ma własnego języka niezależnego od EspoCRM. Mówi językiem **Twojego użytkownika w CRM**: nazwy modułów, etykiety pól, wartości list, komunikaty i formaty pochodzą z Twojej instancji EspoCRM, dokładnie tak jak w przeglądarce.

## :material-translate: Skąd pochodzi język

- Język jest odczytywany z preferencji użytkownika w EspoCRM. Jeśli użytkownik go nie ma, używany jest domyślny język instancji, a na końcu język wybrany na ekranie logowania.
- Ponieważ tłumaczenia pochodzą z serwera, **widać też Twoje dostosowania**: zmienione nazwy modułów, własne pola i własne wartości list pojawiają się z etykietami, które zdefiniowałeś w EspoCRM.
- Menu, okna dialogowe i przyciski samej aplikacji podążają za tym samym językiem. Nieliczne teksty tylko aplikacji, których EspoCRM nie dostarcza (np. w ustawieniach), są przetłumaczone na polski i angielski.

## :material-translate: Różne języki dla różnych kont

Język należy do użytkownika CRM, więc każde konto może mieć własny. Możesz pracować po angielsku na instancji klienta, a po polsku na firmowej, a aplikacja przełącza cały interfejs razem z kontem. Tłumaczenia każdego języka są też trzymane w pamięci podręcznej, więc przełączanie jest szybkie.

## :material-translate: Zmiana języka

Ustawienia → Język → **Język aplikacji i CRM** pokazuje wszystkie języki dostępne w EspoCRM, każdy pod własną nazwą. Po wybraniu:

1. Aplikacja zapisuje go w preferencjach Twojego użytkownika na serwerze.
2. Pobierane są tłumaczenia tego języka, a interfejs uruchamia się w nim ponownie.

!!! note
    Skoro język jest zapisany w Twoim użytkowniku EspoCRM, **ta sama zmiana dotyczy wersji przeglądarkowej EspoCRM** tego użytkownika. To zamierzone: wszędzie widzisz ten sam język. Jeśli aplikacja i przeglądarka mają się różnić, użyj osobnego użytkownika dla aplikacji.

Na ekranie logowania możesz wybrać język jeszcze przed zalogowaniem. Po zalogowaniu przejmuje go język samego użytkownika.

## :material-file-export-outline: Formaty

Daty, godziny, liczby, waluty, imiona i adresy podążają za Twoimi **preferencjami w EspoCRM** (format daty, format godziny, separatory dziesiętny i tysięcy, domyślna waluta), a nie za ustawieniami regionalnymi telefonu. Rekord wygląda tak samo w aplikacji i w przeglądarce.

Czasy są przechowywane przez serwer w UTC i pokazywane w **strefie czasowej urządzenia**, więc spotkanie o 10:00 w przeglądarce pojawia się w telefonie o właściwej lokalnej godzinie.
