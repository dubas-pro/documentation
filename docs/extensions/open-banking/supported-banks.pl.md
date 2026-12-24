---
title: Obsługiwane kraje i banki – Dubas Open Banking
description: Dubas Open Banking obsługuje banki z 30 krajów EOG za pośrednictwem Enable Banking. Sprawdź, czy Twój bank udostępnia AISP i środowisko produkcyjne.
authors:
    - dubas s.c.
---

# Obsługiwane kraje i banki

Rozszerzenie obsługuje banki z 30 krajów Europejskiego Obszaru Gospodarczego. Połączenia z bankami zapewnia i utrzymuje Enable Banking.

## :material-bank-check: Jak sprawdzić swój bank {#checking-your-bank}

Przed rozpoczęciem wyszukaj swój bank na [liście banków obsługiwanych przez Enable Banking](https://enablebanking.com/open-banking-apis). Listę można filtrować według kraju. Upewnij się, że:

- Wśród zintegrowanych interfejsów API jest **AISP** – dostęp do informacji o rachunku, z którego korzysta rozszerzenie. **PISP** (inicjowanie płatności) nie jest wymagany.
- Wśród zintegrowanych środowisk jest **Production**.
- Twój rodzaj rachunku (firmowy lub osobisty) jest obsługiwany.

Podczas tworzenia połączenia bankowego w EspoCRM pole **Bank** zawiera banki dostępne obecnie dla wybranego kraju i rodzaju rachunku.

## :material-earth: Kraje

Strony w tabeli opisują najważniejsze banki w danym kraju, sposób autoryzacji dostępu oraz ewentualne ograniczenia poszczególnych banków.

| Kraj | Kod | Dokumentacja Enable Banking |
| --- | --- | --- |
| Austria | AT | [Banki i szczegóły](https://enablebanking.com/docs/markets/at/) |
| Belgia | BE | [Banki i szczegóły](https://enablebanking.com/docs/markets/be/) |
| Bułgaria | BG | [Banki i szczegóły](https://enablebanking.com/docs/markets/bg/) |
| Chorwacja | HR | [Banki i szczegóły](https://enablebanking.com/docs/markets/hr/) |
| Cypr | CY | [Banki i szczegóły](https://enablebanking.com/docs/markets/cy/) |
| Czechy | CZ | [Banki i szczegóły](https://enablebanking.com/docs/markets/cz/) |
| Dania | DK | [Banki i szczegóły](https://enablebanking.com/docs/markets/dk/) |
| Estonia | EE | [Banki i szczegóły](https://enablebanking.com/docs/markets/ee/) |
| Finlandia | FI | [Banki i szczegóły](https://enablebanking.com/docs/markets/fi/) |
| Francja | FR | [Banki i szczegóły](https://enablebanking.com/docs/markets/fr/) |
| Grecja | GR | [Banki i szczegóły](https://enablebanking.com/docs/markets/gr/) |
| Hiszpania | ES | [Banki i szczegóły](https://enablebanking.com/docs/markets/es/) |
| Holandia | NL | [Banki i szczegóły](https://enablebanking.com/docs/markets/nl/) |
| Irlandia | IE | [Banki i szczegóły](https://enablebanking.com/docs/markets/ie/) |
| Islandia | IS | [Banki i szczegóły](https://enablebanking.com/docs/markets/is/) |
| Liechtenstein | LI | [Banki i szczegóły](https://enablebanking.com/docs/markets/li/) |
| Litwa | LT | [Banki i szczegóły](https://enablebanking.com/docs/markets/lt/) |
| Luksemburg | LU | [Banki i szczegóły](https://enablebanking.com/docs/markets/lu/) |
| Łotwa | LV | [Banki i szczegóły](https://enablebanking.com/docs/markets/lv/) |
| Malta | MT | [Banki i szczegóły](https://enablebanking.com/docs/markets/mt/) |
| Niemcy | DE | [Banki i szczegóły](https://enablebanking.com/docs/markets/de/) |
| Norwegia | NO | [Banki i szczegóły](https://enablebanking.com/docs/markets/no/) |
| Polska | PL | [Banki i szczegóły](https://enablebanking.com/docs/markets/pl/) |
| Portugalia | PT | [Banki i szczegóły](https://enablebanking.com/docs/markets/pt/) |
| Rumunia | RO | [Banki i szczegóły](https://enablebanking.com/docs/markets/ro/) |
| Szwecja | SE | [Banki i szczegóły](https://enablebanking.com/docs/markets/se/) |
| Słowacja | SK | [Banki i szczegóły](https://enablebanking.com/docs/markets/sk/) |
| Słowenia | SI | [Banki i szczegóły](https://enablebanking.com/docs/markets/si/) |
| Węgry | HU | [Banki i szczegóły](https://enablebanking.com/docs/markets/hu/) |
| Włochy | IT | [Banki i szczegóły](https://enablebanking.com/docs/markets/it/) |

!!! note
    Listą banków zarządza Enable Banking i może ona ulegać zmianom. Jeśli Twojego banku brakuje na liście lub połączenie nie działa, skontaktuj się z Enable Banking.

## :material-link-variant: Przydatne linki

- [Lista obsługiwanych banków](https://enablebanking.com/open-banking-apis)
- [Informacje dla poszczególnych krajów](https://enablebanking.com/docs/markets/)
- [Aktywacja aplikacji produkcyjnej z własnymi rachunkami](https://enablebanking.com/docs/api/linked-accounts/)
- [Najczęściej zadawane pytania](https://enablebanking.com/docs/faq/)
