---
title: Baza wiedzy – Dubas Chat
description: Wyszukiwanie i udostępnianie artykułów z Bazy wiedzy EspoCRM w widżecie czatu i w konsoli.
authors:
    - dubas s.c.
---

# Baza wiedzy

Dubas Chat korzysta z **Bazy wiedzy** EspoCRM (artykuły Bazy wiedzy). Odwiedzający mogą wyszukiwać artykuły w widżecie, a agenci mogą znajdować je w konsoli i udostępniać w rozmowie.

## :material-magnify: Włączanie wyszukiwania w widżecie

1. W widżecie zaznacz **Knowledge base in widget**.
2. Wybierz **KB categories** (kategorie bazy wiedzy). Wyszukiwać można tylko artykuły z tych kategorii.

!!! warning "Zawsze wybieraj kategorie"
    Jeśli nie wybierzesz żadnej kategorii, anonimowi odwiedzający mogą znaleźć każdy artykuł ze statusem *Published*, w tym artykuły opublikowane tylko dla konkretnego portalu. Wybierz kategorie przeznaczone do publicznego udostępnienia.

## :material-translate: Język

Wyniki wyszukiwania są ograniczone do języka czatu:

- w widżecie – do języka, którego używa odwiedzający,
- w konsoli – do języka otwartej rozmowy.

Artykuły z pustym polem **Language** są traktowane jako obowiązujące we wszystkich językach. Ustaw język w swoich artykułach, aby odwiedzający widzieli tylko te, które potrafią przeczytać.

## :material-book-open-page-variant-outline: Czytanie artykułów

Odwiedzający otwierają artykuł wewnątrz widżetu. Panel artykułu przewija się niezależnie i można go zamknąć przyciskiem ✕, klawiszem Esc lub kliknięciem poza nim. Przed wyświetleniem kod HTML artykułu jest oczyszczany: skrypty, formularze i niebezpieczne linki są usuwane.

## :material-share-variant-outline: Udostępnianie artykułów

Agenci wyszukują artykuły w konsoli i wysyłają je odwiedzającemu jako kartę z linkiem. Udostępnione artykuły otwierają się w widżecie niezależnie od ich języka.
