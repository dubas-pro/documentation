---
title: Embedding the Widget – Dubas Chat
description: Embedding the Dubas Chat widget on your website, embed attributes, JavaScript API and verified logged-in users.
authors:
    - dubas s.c.
---

# Embedding the widget

## :material-code-tags: Basic embed code

Copy the snippet from the **Embed code** field of the widget and paste it before `</body>` on your website:

```html
<script src="https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js"
        data-key="YOUR_PUBLIC_KEY" async></script>
```

Before it works, add your website domain to **Allowed domains** on the widget. The widget page is served with `frame-ancestors` built from this list, so browsers refuse to show it on other sites.

## :material-format-list-bulleted: Attributes

| Attribute | Values | Description |
|---|---|---|
| `data-key` | public key | Required. Identifies the widget. |
| `data-mode` | `bubble` (default), `popup`, `inline`, `page` | Floating bubble, centered popup, chat embedded in page content, or full-page chat. |
| `data-target` | CSS selector | Container for `inline` mode. Default `#dubas-chat`. |
| `data-width` | 300–640 | Width of the bubble window in px. Overrides the widget setting. |
| `data-height` | bubble: 400–1100; inline: `640`, `640px`, `80vh`, `100%` | Height of the bubble window, or of the inline chat. |
| `data-lang` | e.g. `en-US,pl` | Preferred languages. Default: the browser languages. |
| `data-theme` | theme name | Overrides the widget theme on this page. |
| `data-position` | `left`, `right` | Overrides the bubble position on this page. |
| `data-title` | text | Accessible title of the iframe. |

### Inline chat

```html
<div id="dubas-chat" style="max-width: 720px; margin: auto"></div>
<script src="https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js"
        data-key="YOUR_PUBLIC_KEY" data-mode="inline" data-height="80vh" async></script>
```

The inline chat always takes 100% of the container width. Control the width with CSS on the container. Invalid `data-height` values fall back to `640px`.

## :material-language-javascript: JavaScript API

The loader exposes `window.DubasChat`:

```js
DubasChat.open();
DubasChat.close();
DubasChat.toggle();
DubasChat.setVisitor({ firstName: 'Anna', email: 'anna@example.com' });
```

With several widgets on one page, use the widget key: `DubasChat['YOUR_PUBLIC_KEY'].open()`.

Any element with the `data-dubas-chat-open` attribute opens the chat on click:

```html
<a href="#" data-dubas-chat-open>Chat with us</a>
<a href="#" data-dubas-chat-open="YOUR_PUBLIC_KEY">Chat with sales</a>
```

`setVisitor` pre-fills the pre-chat form. Field names are the `name` values from the pre-chat form definition.

## :material-account-check-outline: Logged-in users

If your website knows who the user is, it can mark the chat as verified, so agents see the real CRM records and history immediately.

1. Set **Identity verification secret** on the widget.
2. On your server, compute an HMAC-SHA256 of the user's e-mail in lowercase, using that secret.
3. Pass it to the widget together with the e-mail:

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

!!! danger "Never expose the secret"
    Compute the hash on the server. The secret must never appear in the page source or in JavaScript.

## :material-numeric: Conversation codes

An agent can create a conversation and send the customer a code or a link. The link opens your page with `?dubas-chat-join=CODE`. The loader removes the parameter from the address bar and opens the chat. Codes are single use and expire after **Conversation code validity**.

## :material-swap-horizontal: Moving between pages

The chat session is kept in the widget's own storage, so a visitor can move between pages of the same site and continue the conversation. Agents see a note in the console when the visitor opens another page.

Browsers partition storage per site, so a conversation does not continue between different domains (for example `example.com` and `shop.example.org`). Subdomains of the same domain work.

## :material-cached: Caching and CDN

`widget.js` and `widget.css` are versioned automatically after each update. `loader.js` is included by your pages without a version, so a CDN or the browser may keep serving an old copy after an update. Either purge `loader.js` in your CDN after updates, or add a version parameter to the embed code and change it when you update:

```html
<script src="https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js?v=19" data-key="…" async></script>
```

## :material-theme-light-dark: Dark websites

The chat frame is transparent. If you see a white rectangle around the widget, your page or CDN is serving an old `loader.js`. See [Troubleshooting](troubleshooting.md#white-background-around-the-widget).
