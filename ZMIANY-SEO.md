# Co zostało zrobione (gałąź `seo/docs-2026-12`)

Plik roboczy, tylko do przejrzenia. Nie commitować.

Nic nie jest zacommitowane ani wypchnięte. Wszystko leży lokalnie w gałęzi `seo/docs-2026-12`.

---

## 1. Paczka SEO (P0)

Nałożona bez zmian z `docs-dubas-pro-seo.patch` + obrazek `og-card.png` z zipa.

Co to daje, prostymi słowami:

- **Kopie stron bez tłumaczenia są ukryte przed Google.** Jeśli strona nie ma wersji PL albo DE, MkDocs pokazuje pod `/pl/` i `/de/` angielski tekst. Takie strony (126 sztuk) dostają teraz `noindex` i znikają z sitemapy.
- **Google wie, które strony są tłumaczeniami.** Strony z wersjami językowymi mają tagi `hreflang` (en, pl, de, x-default).
- **Ładne podglądy linków.** Po wklejeniu linku na LinkedIn, Facebooka czy do komunikatora pojawia się tytuł, opis i obrazek (tagi `og:`).
- **Dane strukturalne.** Każda strona ma opis JSON-LD typu `TechArticle`, który pomaga Google i AI zrozumieć, czym jest strona.
- **Opisy stron.** Jeśli strona nie ma własnego opisu, hook (`hooks/seo.py`) bierze pierwszy sensowny akapit.
- **Tytuły po polsku i niemiecku.** Zamiast „- Documentation” jest „- Dokumentacja dubas s.c.” albo „- dubas s.c. Dokumentation”.
- **robots.txt** z linkiem do sitemapy.
- **llms.txt** (plik dla AI) jest generowany przez własny skrypt. Wcześniej miał 632 bajty i błędne linki `/de/`.
- **Cookies i RODO.** Matomo i czat ładują się dopiero po zgodzie w banerze. Wcześniej ładowały się od razu.
- **Stopka.** Rok liczony przy buildzie zamiast przez `document.write`.
- **Deploy.** Po buildzie CI czyści sitemapę i generuje llms.txt, a dopiero potem publikuje.

Twoja wcześniejsza zmiana w `requirements.txt` jest odłożona w `git stash` („local requirements.txt before SEO patch”).

## 2. Bloki „Kup / cena / demo” (P1-02)

- Każda główna strona rozszerzenia (46 plików w EN, PL i DE) ma na górze i na dole ramkę z linkiem do produktu w sklepie i minimalną wersją EspoCRM.
- Linki mają dopisek `?ref=docs`, żeby w Matomo było widać ruch z dokumentacji do sklepu.
- Usunięte zostały stare ramki „Purchase”, „Order Now” i „Product page”, które prowadziły do formularza kontaktowego, krótkich linków albo marketplace.
- Booking linkuje do `dubas.pro/product/booking-extension/`, a wszystkie pozostałe produkty do devcrm.it (w PL do wersji `/pl/`).
- Wymagania są wzięte ze strony dokumentacji, nie ze sklepu.

## 3. Linki bez przekierowań (P1-03)

- Krótkie linki typu `dubas.pro/link/time-tracker` i `devcrm.it/uuid` zamienione na pełne adresy produktów.
- Link do Sales Packa (`dubas.pro/link/sp`) zostawiony.
- Na stronach „Jak kupić” adres e-mail to teraz `contact@devcrm.it` we wszystkich językach.
- Linki do formularza kontaktowego w sekcjach wsparcia (Booking, KSeF offline) zostawione, bo nie dotyczą zakupu.

## 4. Opisy stron (P1-04)

- 14 stron bez opisu dostało ręczny opis (140–160 znaków): kontakt, instalacja, zakup, Custom Formulas, profil testowy KSeF, plany i subskrypcje PayPal.
- 22 opisy głównych stron rozszerzeń przepisane, bo urywały się w połowie zdania albo były za krótkie lub za długie (KSeF, PayPal, Stripe, DAV, GUS, Booking DE, Chat, Send, Time Tracker).
- Strona **Licencja** była pusta. Teraz jest w 3 językach:
  - większość darmowych rozszerzeń ma GNU GPL v3,
  - każdy produkt może mieć inną licencję i trzeba ją sprawdzić,
  - tabela 12 publicznych repozytoriów z licencjami (Gotenberg ma AGPL-3.0).

## 5. Strony `/llms/` ukryte przed Google (P1-05)

- `docs/llms/index.md` i `docs/llms/contact.md` mają `noindex`.
- W `overrides/main.html` można teraz ustawić `robots:` w nagłówku dowolnej strony.

## 6. Dane dla AI (llms.txt)

- Na początku `llms.txt` jest lista **wszystkich publicznych produktów** z rodzajem ceny i linkami do dokumentacji i sklepu:
  - na wycenę: KSeF, QuickBooks, GUS, Booking, Chat,
  - z ceną w sklepie: PayPal, Stripe, DAV, Time Tracker, Send, Cal.com, Tawk.to, WooCommerce, VIES,
  - darmowe, open source: 9 rozszerzeń.
- Kwot nie ma, bo szybko by się zdezaktualizowały.
- Poprawiony błąd: strony DAV i PayPal (bez nagłówka H1) wcześniej w ogóle nie trafiały do llms.txt.
- Stara strona `docs/llms/index.md` uzupełniona o Booking, Chat i QuickBooks. Link Dark Theme wskazywał na Light Theme i jest poprawiony.

## 7. Usunięty kod hooków (Dubas Chat)

- Strona **Hooki i zdarzenia** (EN, PL, DE) nie ma już kodu PHP. Usunięte:
  - przykładowe klasy hooków,
  - ścieżka i przestrzeń nazw,
  - lista pól `$hookData`,
  - wywołanie `markDelivered`,
  - format wpisów w logu.
- Została lista zdarzeń (do Workflows i BPM), pola `lifecycleEvent` i `lifecycleEventAt`, zasada dostarczania kodów tylko na adres z CRM i link do kontaktu.
- W rozwiązywaniu problemów Chatu usunięte wskazówki o przestrzeni nazw, nazwie klasy i formacie logów.
- W całej dokumentacji nie ma już żadnego kodu PHP (bloków ani składni `'klucz' => 'wartość'`):
  - Booking (instalacja, ustawienia, domena), Chat (proxy) i KSeF (parametry konfiguracji): zamiast kodu jest zdanie, co i gdzie ustawić, np. „`ksefInvoiceIssuedStatusValue` = `Sent`”,
  - Chat (osadzanie widżetu): przykład bez PHP, z wartościami zastępczymi,
  - Address: przykład `US` = `United States`.
- Zostały komendy konsolowe KSeF (`php bin/command …`), bo to polecenia do uruchomienia, a nie kod rozszerzenia.
- Usunięte wewnętrzne ścieżki plików rozszerzeń (`client/custom/modules/…`):
  - Chat: w przykładach jest `LOADER_URL` i informacja, że adres jest w polu **Embed code** widżetu,
  - Booking: w przykładach są `EMBED_SCRIPT_URL` i `BOOKING_PAGE_URL`, a kto nie zna adresu skryptu, ma się z nami skontaktować,
  - z rozwiązywania problemów Chatu usunięte polecenie `curl`.
- Usunąłem przykłady JavaScript z Chatu (Osadzanie, EN/PL/DE): sekcję „JavaScript API” (`DubasChat.open()`, `setVisitor` itd.) zastąpiła sekcja „Otwieranie czatu ze strony” z samym atrybutem `data-dubas-chat-open`, a przykład `<script>` dla zalogowanych użytkowników zastąpiłem opisem i linkiem do kontaktu. Z opisów stron (description) usunąłem „JavaScript API”.

---

## Do zrobienia przed wdrożeniem

1. **Chat:** podmienić treść `devcrm.it/product/chat/` na live chat. Dziś to strona „Chat boards”.
2. **VIES:** opublikować produkt. Dziś link zwraca 404.
3. **KSeF w sklepie:** zmienić wymaganie z 9.2.0 na 9.3.0.
4. **Cloudflare (P1-01):** sprawdzić, czy Cloudflare nie podmienia robots.txt.
5. **Ręczny test zgody:** w czystej przeglądarce sprawdzić, że Matomo i czat ładują się dopiero po zaznaczeniu zgody.

## Do wiadomości

- Lokalny `mkdocs build --strict` nie przechodzi tylko dlatego, że nowe pliki `license.pl.md` i `license.de.md` nie mają historii w gicie. Po commicie ostrzeżenie zniknie.
- DAV: sklep pisze „niezgodne z EspoCRM 9.x”, dokumentacja nie. Zostawione, bo trwają prace nad zgodnością.
- Strony produktów na dubas.pro mają canonical wskazujący na `dashboard.dubas.pro`. To błąd po stronie dubas.pro, nie tego repozytorium.

## Jak przejrzeć

- `git diff -- '*.md'` – zmiany w treści dokumentacji
- `git diff -- mkdocs.yml overrides Makefile .github requirements.txt requirements.lock` – zmieniona konfiguracja
- `git status` – nowe pliki, których `git diff` nie pokazuje: `hooks/seo.py`, `scripts/`, `overrides/partials/copyright.html`, `docs/robots.txt`, `docs/images/og-card.png`, `docs/license.pl.md`, `docs/license.de.md`
- `/tmp/venv312/bin/mkdocs serve` – podgląd strony
