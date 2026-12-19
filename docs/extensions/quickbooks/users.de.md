---
title: Mitarbeiter & Lieferanten – QuickBooks-Integration
description: Verknüpfung von EspoCRM-Benutzern mit Mitarbeitern und Lieferanten in QuickBooks.
authors:
    - dubas s.c.
---

# Mitarbeiter & Lieferanten

EspoCRM-**Benutzer** können mit **Mitarbeitern (Employees)** und **Lieferanten (Vendors)** in QuickBooks verknüpft werden. Lieferanten sind hier beispielsweise freie Mitarbeiter, die für Sie tätig sind.

## :material-account-plus-outline: EspoCRM → QuickBooks

- Aktivieren Sie **Quickbooks Employee** bei einem Benutzer, um ihn in QuickBooks als Mitarbeiter anzulegen.
- Aktivieren Sie **Quickbooks Vendor** bei einem Benutzer, um ihn in QuickBooks als Lieferanten anzulegen.
- Wird ein verknüpfter Benutzer in EspoCRM gelöscht, wird der Mitarbeiter in QuickBooks **deaktiviert**. QuickBooks erlaubt kein Löschen von Mitarbeitern.

## :material-account-arrow-left-outline: QuickBooks → EspoCRM

- In QuickBooks erstellte oder geänderte Mitarbeiter und Lieferanten werden über die **E-Mail-Adresse** EspoCRM-Benutzern zugeordnet und aktualisiert.
- Wird ein Mitarbeiter oder Lieferant in QuickBooks gelöscht, wird der EspoCRM-Benutzer lediglich von QuickBooks **getrennt**. Das Benutzerkonto selbst wird nie entfernt.

## :material-link-variant: Vorhandenen Benutzer verknüpfen

Existiert ein Mitarbeiter bereits in beiden Systemen, öffnen Sie den Benutzer in EspoCRM und wählen Sie im Menü **Link User to Employee in QuickBooks**. EspoCRM findet den passenden Mitarbeiter in QuickBooks und verknüpft beide Datensätze.
