---
title: Widget einbetten – Dubas Chat
description: Das Dubas-Chat-Widget auf Ihrer Website einbetten – Attribute, JavaScript-API und verifizierte angemeldete Benutzer.
authors:
    - dubas s.c.
---

# Widget einbetten

## :material-code-tags: Einfacher Einbettungscode

Kopieren Sie den Code aus dem Feld **Embed code** des Widgets und fügen Sie ihn auf Ihrer Website vor `</body>` ein:

```html
<script src="https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js"
        data-key="YOUR_PUBLIC_KEY" async></script>
```

Damit das Widget funktioniert, tragen Sie zuvor die Domain Ihrer Website unter **Allowed domains** (erlaubte Domains) am Widget ein. Die Widget-Seite wird mit einer aus dieser Liste erzeugten `frame-ancestors`-Direktive ausgeliefert, sodass Browser die Anzeige auf anderen Websites verweigern.

## :material-format-list-bulleted: Attribute

| Attribut | Werte | Beschreibung |
|---|---|---|
| `data-key` | öffentlicher Schlüssel | Pflichtangabe. Identifiziert das Widget. |
| `data-mode` | `bubble` (Standard), `popup`, `inline`, `page` | Schwebende Chat-Blase, zentriertes Popup, in den Seiteninhalt eingebetteter Chat oder ganzseitiger Chat. |
| `data-target` | CSS-Selektor | Container für den Modus `inline`. Standard `#dubas-chat`. |
| `data-width` | 300–640 | Breite des Chat-Fensters in px. Überschreibt die Einstellung des Widgets. |
| `data-height` | Blase: 400–1100; inline: `640`, `640px`, `80vh`, `100%` | Höhe des Chat-Fensters oder des eingebetteten Chats. |
| `data-lang` | z. B. `en-US,pl` | Bevorzugte Sprachen. Standard: die Browsersprachen. |
| `data-theme` | Name des Themes | Überschreibt das Theme des Widgets auf dieser Seite. |
| `data-position` | `left`, `right` | Überschreibt die Position der Chat-Blase auf dieser Seite. |
| `data-title` | Text | Barrierefreier Titel des iframes. |

### Eingebetteter Chat

```html
<div id="dubas-chat" style="max-width: 720px; margin: auto"></div>
<script src="https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js"
        data-key="YOUR_PUBLIC_KEY" data-mode="inline" data-height="80vh" async></script>
```

Der eingebettete Chat nimmt immer 100 % der Containerbreite ein. Steuern Sie die Breite per CSS am Container. Ungültige Werte für `data-height` werden durch `640px` ersetzt.

## :material-language-javascript: JavaScript-API

Der Loader stellt `window.DubasChat` bereit:

```js
DubasChat.open();
DubasChat.close();
DubasChat.toggle();
DubasChat.setVisitor({ firstName: 'Anna', email: 'anna@example.com' });
```

Bei mehreren Widgets auf einer Seite verwenden Sie den Widget-Schlüssel: `DubasChat['YOUR_PUBLIC_KEY'].open()`.

Jedes Element mit dem Attribut `data-dubas-chat-open` öffnet den Chat per Klick:

```html
<a href="#" data-dubas-chat-open>Chat with us</a>
<a href="#" data-dubas-chat-open="YOUR_PUBLIC_KEY">Chat with sales</a>
```

`setVisitor` füllt das Formular vor dem Chat vorab aus. Die Feldnamen entsprechen den `name`-Werten aus der Definition des Formulars.

## :material-account-check-outline: Angemeldete Benutzer { #logged-in-users }

Wenn Ihre Website weiß, wer der Benutzer ist, kann sie den Chat als verifiziert kennzeichnen. Agenten sehen dann sofort die tatsächlichen CRM-Datensätze und den Verlauf.

1. Legen Sie am Widget das **Identity verification secret** fest.
2. Berechnen Sie auf Ihrem Server mit diesem Secret einen HMAC-SHA256 der E-Mail-Adresse des Benutzers in Kleinbuchstaben.
3. Übergeben Sie ihn zusammen mit der E-Mail-Adresse an das Widget:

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

!!! danger "Das Secret niemals offenlegen"
    Berechnen Sie den Hash auf dem Server. Das Secret darf niemals im Quelltext der Seite oder in JavaScript erscheinen.

## :material-numeric: Unterhaltungscodes

Ein Agent kann eine Unterhaltung anlegen und dem Kunden einen Code oder einen Link senden. Der Link öffnet Ihre Seite mit `?dubas-chat-join=CODE`. Der Loader entfernt den Parameter aus der Adresszeile und öffnet den Chat. Codes sind nur einmal verwendbar und verfallen nach Ablauf von **Conversation code validity**.

## :material-swap-horizontal: Wechsel zwischen Seiten

Die Chat-Sitzung wird im eigenen Speicher des Widgets gehalten. Ein Besucher kann daher zwischen den Seiten derselben Website wechseln und die Unterhaltung fortsetzen. Öffnet der Besucher eine andere Seite, sehen Agenten einen Hinweis in der Konsole.

Browser trennen den Speicher pro Website, daher wird eine Unterhaltung nicht über verschiedene Domains hinweg fortgesetzt (zum Beispiel `example.com` und `shop.example.org`). Subdomains derselben Domain funktionieren.

## :material-cached: Caching und CDN { #caching-and-cdn }

`widget.js` und `widget.css` werden nach jeder Aktualisierung automatisch versioniert. `loader.js` wird von Ihren Seiten ohne Version eingebunden, sodass ein CDN oder der Browser nach einer Aktualisierung möglicherweise weiterhin eine alte Kopie ausliefert. Leeren Sie entweder `loader.js` nach Aktualisierungen in Ihrem CDN, oder ergänzen Sie den Einbettungscode um einen Versionsparameter und ändern Sie ihn bei jeder Aktualisierung:

```html
<script src="https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js?v=19" data-key="…" async></script>
```

## :material-theme-light-dark: Dunkle Websites

Der Chat-Rahmen ist transparent. Sehen Sie ein weißes Rechteck um das Widget, liefert Ihre Seite oder Ihr CDN eine alte `loader.js` aus. Siehe [Fehlerbehebung](troubleshooting.md#white-background-around-the-widget).
