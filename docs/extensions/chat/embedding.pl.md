---
title: Osadzanie widżetu – Dubas Chat
description: Osadzanie widżetu Dubas Chat na stronie internetowej, atrybuty kodu osadzenia, API JavaScript i zweryfikowani zalogowani użytkownicy.
authors:
    - dubas s.c.
---

# Osadzanie widżetu

## :material-code-tags: Podstawowy kod osadzenia

Skopiuj fragment kodu z pola **Embed code** widżetu i wklej go na swojej stronie przed `</body>`:

```html
<script src="https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js"
        data-key="YOUR_PUBLIC_KEY" async></script>
```

Aby widżet zadziałał, dodaj domenę swojej strony w polu **Allowed domains** widżetu. Strona widżetu jest serwowana z nagłówkiem `frame-ancestors` zbudowanym z tej listy, więc przeglądarki odmawiają wyświetlenia go na innych stronach.

## :material-format-list-bulleted: Atrybuty

| Atrybut | Wartości | Opis |
|---|---|---|
| `data-key` | klucz publiczny | Wymagany. Identyfikuje widżet. |
| `data-mode` | `bubble` (domyślnie), `popup`, `inline`, `page` | Pływający dymek, wyśrodkowane okno, czat osadzony w treści strony lub czat na całą stronę. |
| `data-target` | selektor CSS | Kontener dla trybu `inline`. Domyślnie `#dubas-chat`. |
| `data-width` | 300–640 | Szerokość okna dymka w px. Zastępuje ustawienie widżetu. |
| `data-height` | dymek: 400–1100; inline: `640`, `640px`, `80vh`, `100%` | Wysokość okna dymka lub czatu osadzonego w treści. |
| `data-lang` | np. `en-US,pl` | Preferowane języki. Domyślnie: języki przeglądarki. |
| `data-theme` | nazwa motywu | Zastępuje motyw widżetu na tej stronie. |
| `data-position` | `left`, `right` | Zastępuje położenie dymka na tej stronie. |
| `data-title` | tekst | Dostępny tytuł elementu iframe (dla czytników ekranu). |

### Czat osadzony w treści

```html
<div id="dubas-chat" style="max-width: 720px; margin: auto"></div>
<script src="https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js"
        data-key="YOUR_PUBLIC_KEY" data-mode="inline" data-height="80vh" async></script>
```

Czat osadzony w treści zawsze zajmuje 100% szerokości kontenera. Szerokość ustawisz za pomocą CSS kontenera. Nieprawidłowe wartości `data-height` są zastępowane wartością `640px`.

## :material-language-javascript: API JavaScript

Skrypt ładujący udostępnia obiekt `window.DubasChat`:

```js
DubasChat.open();
DubasChat.close();
DubasChat.toggle();
DubasChat.setVisitor({ firstName: 'Anna', email: 'anna@example.com' });
```

Jeśli na jednej stronie jest kilka widżetów, użyj klucza widżetu: `DubasChat['YOUR_PUBLIC_KEY'].open()`.

Każdy element z atrybutem `data-dubas-chat-open` otwiera czat po kliknięciu:

```html
<a href="#" data-dubas-chat-open>Chat with us</a>
<a href="#" data-dubas-chat-open="YOUR_PUBLIC_KEY">Chat with sales</a>
```

`setVisitor` wstępnie wypełnia formularz przed rozmową. Nazwy pól to wartości `name` z definicji tego formularza.

## :material-account-check-outline: Zalogowani użytkownicy { #logged-in-users }

Jeśli Twoja strona wie, kim jest użytkownik, może oznaczyć rozmowę jako zweryfikowaną. Agenci od razu widzą wtedy właściwe rekordy CRM i historię.

1. Ustaw **Identity verification secret** w widżecie.
2. Na swoim serwerze oblicz HMAC-SHA256 adresu e-mail użytkownika zapisanego małymi literami, używając tego sekretu.
3. Przekaż wynik do widżetu razem z adresem e-mail:

```php
<?php $hash = hash_hmac('sha256', strtolower(trim($user->email)), $widgetIdentitySecret); ?>
<script>
  window.addEventListener('load', function () {
    DubasChat.setVisitor({
      email: <?= json_encode($user->email) ?>,
      firstName: <?= json_encode($user->firstName) ?>,
      identityHash: <?= json_encode($hash) ?>
    });
  });
</script>
```

!!! danger "Nigdy nie ujawniaj sekretu"
    Obliczaj skrót na serwerze. Sekret nie może pojawić się w źródle strony ani w kodzie JavaScript.

## :material-numeric: Kody rozmów

Agent może utworzyć rozmowę i wysłać klientowi kod lub link. Link otwiera Twoją stronę z parametrem `?dubas-chat-join=CODE`. Skrypt ładujący usuwa ten parametr z paska adresu i otwiera czat. Kody są jednorazowe i wygasają po czasie ustawionym w **Conversation code validity**.

## :material-swap-horizontal: Przechodzenie między stronami

Sesja czatu jest przechowywana we własnej pamięci widżetu, więc odwiedzający może przechodzić między podstronami tej samej witryny i kontynuować rozmowę. Agenci widzą w konsoli informację, gdy odwiedzający otworzy inną stronę.

Przeglądarki rozdzielają pamięć według witryn, więc rozmowa nie jest kontynuowana między różnymi domenami (na przykład `example.com` i `shop.example.org`). Subdomeny tej samej domeny działają.

## :material-cached: Pamięć podręczna i CDN { #caching-and-cdn }

`widget.js` i `widget.css` są wersjonowane automatycznie po każdej aktualizacji. `loader.js` jest dołączany do Twoich stron bez wersji, więc CDN lub przeglądarka mogą po aktualizacji nadal serwować starą kopię. Po aktualizacji wyczyść `loader.js` w CDN albo dodaj parametr wersji do kodu osadzenia i zmieniaj go przy każdej aktualizacji:

```html
<script src="https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js?v=19" data-key="…" async></script>
```

## :material-theme-light-dark: Ciemne strony

Ramka czatu jest przezroczysta. Jeśli widzisz biały prostokąt wokół widżetu, Twoja strona lub CDN serwuje starą wersję `loader.js`. Zobacz [Rozwiązywanie problemów](troubleshooting.md#white-background-around-the-widget).
