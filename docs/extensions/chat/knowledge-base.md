---
title: Knowledge Base – Dubas Chat
description: Searching and sharing EspoCRM Knowledge Base articles in the chat widget and the console.
authors:
    - dubas s.c.
---

# Knowledge base

Dubas Chat uses the EspoCRM **Knowledge Base** (Knowledge Base Articles). Visitors can search articles in the widget, and agents can find articles in the console and share them in the chat.

## :material-magnify: Enabling search in the widget

1. On the widget, check **Knowledge base in widget**.
2. Select **KB categories**. Only articles from these categories are searchable.

!!! warning "Always select categories"
    If no category is selected, every article with status *Published* may be found by anonymous visitors, including articles published only for a particular portal. Select the categories that are meant to be public.

## :material-translate: Language

Search results are limited to the chat language:

- in the widget, the language the visitor uses,
- in the console, the language of the open conversation.

Articles with an empty **Language** field are treated as valid for all languages. Set the language on your articles so that visitors only see articles they can read.

## :material-book-open-page-variant-outline: Reading articles

Visitors open an article inside the widget. The article panel scrolls independently and can be closed with the ✕ button, the Esc key or by clicking outside it. Article HTML is sanitized before it is shown: scripts, forms and unsafe links are removed.

## :material-share-variant-outline: Sharing articles

Agents search articles in the console and send them to the visitor as a link card. Shared articles open in the widget regardless of their language.
