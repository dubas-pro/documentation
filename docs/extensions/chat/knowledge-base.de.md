---
title: Wissensdatenbank – Dubas Chat
description: Artikel der EspoCRM-Wissensdatenbank im Chat-Widget und in der Konsole suchen und teilen.
authors:
    - dubas s.c.
---

# Wissensdatenbank

Dubas Chat nutzt die **Wissensdatenbank** von EspoCRM (Wissensdatenbank-Artikel). Besucher können im Widget nach Artikeln suchen, und Agenten können Artikel in der Konsole finden und im Chat teilen.

## :material-magnify: Suche im Widget aktivieren

1. Aktivieren Sie am Widget die Option **Knowledge base in widget**.
2. Wählen Sie **KB categories** aus. Nur Artikel aus diesen Kategorien sind durchsuchbar.

!!! warning "Immer Kategorien auswählen"
    Ist keine Kategorie ausgewählt, können anonyme Besucher jeden Artikel mit dem Status *Published* finden – einschließlich Artikeln, die nur für ein bestimmtes Portal veröffentlicht wurden. Wählen Sie die Kategorien aus, die öffentlich sein sollen.

## :material-translate: Sprache

Suchergebnisse sind auf die Sprache des Chats beschränkt:

- im Widget auf die Sprache, die der Besucher verwendet,
- in der Konsole auf die Sprache der geöffneten Unterhaltung.

Artikel mit leerem Feld **Sprache** gelten für alle Sprachen. Legen Sie die Sprache Ihrer Artikel fest, damit Besucher nur Artikel sehen, die sie auch lesen können.

## :material-book-open-page-variant-outline: Artikel lesen

Besucher öffnen einen Artikel direkt im Widget. Das Artikelpanel scrollt unabhängig und lässt sich mit der Schaltfläche ✕, der Esc-Taste oder durch einen Klick außerhalb schließen. Das HTML des Artikels wird vor der Anzeige bereinigt: Skripte, Formulare und unsichere Links werden entfernt.

## :material-share-variant-outline: Artikel teilen

Agenten suchen Artikel in der Konsole und senden sie dem Besucher als Link-Karte. Geteilte Artikel öffnen sich im Widget unabhängig von ihrer Sprache.
