---
title: Formularze – Dubas Chat
description: Formularze przed rozmową oraz formularze czatu wysyłane przez agentów lub asystenta AI w trakcie rozmowy.
authors:
    - dubas s.c.
---

# Formularze

Dubas Chat ma dwa rodzaje formularzy: **formularz przed rozmową** (pre-chat form) definiowany w widżecie oraz **formularze czatu**, które agenci (lub asystent AI) mogą wysłać w trakcie rozmowy.

## :material-form-select: Formularz przed rozmową { #pre-chat-form }

Ustaw pole **Pre-chat form fields (JSON)** w widżecie. Pozostaw je puste, aby użyć domyślnego formularza: imię, nazwisko i e-mail.

```json
[
  {"name": "firstName", "type": "text", "label": "@fieldFirstName", "required": true, "half": true},
  {"name": "lastName", "type": "text", "label": "@fieldLastName", "half": true},
  {"name": "email", "type": "email", "label": "@fieldEmail", "required": true},
  {"name": "category", "type": "select", "label": "Topic", "options": ["sales", "support"]},
  {"name": "message", "type": "textarea", "label": "How can we help?"}
]
```

| Właściwość | Opis |
|---|---|
| `name` | Nazwa pola. `firstName`, `lastName`, `email`, `phone`, `category` i `message` są rozpoznawane i zapisywane w rozmowie. |
| `type` | `text`, `email`, `tel`, `select`, `textarea`, `checkbox`. |
| `label` | Tekst lub klucz tłumaczenia zaczynający się od `@`. |
| `required` | Pole musi zostać wypełnione. |
| `half` | Dwa pola z `half` są wyświetlane w jednym wierszu. |

Etykiety dla poszczególnych języków przetłumaczysz w **Texts in other languages → Field labels (JSON)**.

## :material-form-textbox: Formularze czatu

*Chat Forms* są wysyłane w trakcie rozmowy, na przykład w celu zebrania numeru telefonu do oddzwonienia.

| Pole | Opis |
|---|---|
| Internal name | Unikalna nazwa używana przez agentów i asystenta AI. |
| Title for customer, Message to customer | Wyświetlane nad formularzem w widżecie. |
| Fields (JSON) | Ten sam format co w formularzu przed rozmową, dodatkowo typy `number` i `date` oraz opcjonalna właściwość `mapTo`. |
| Button text | Etykieta przycisku wysyłania. |
| Save to Contact/Lead | Wartości pól z `mapTo` (na przykład `phoneNumber`, `title`, `website`, `addressCity`, `accountName` dla Potencjalnych klientów) są zapisywane w **pustych** polach Kontaktu lub Potencjalnego klienta (Lead) powiązanego z rozmową. |
| Identify customer in CRM | Po wysłaniu formularza klient jest wyszukiwany po adresie e-mail (najpierw wśród Kontaktów, potem Potencjalnych klientów). Jeśli nie ma takiego rekordu, tworzony i powiązywany jest nowy Potencjalny klient (Lead). Istniejące rekordy są tylko sugerowane do czasu weryfikacji tożsamości. Formularz musi zawierać pole e-mail. |
| Available to the AI assistant | Asystent AI może zaproponować ten formularz. Zobacz niżej. |

Klient może wypełnić formularz lub go odrzucić. W rozmowie może być otwarty tylko jeden formularz naraz. Przesłane wartości są zapisywane w rozmowie i wyświetlane agentom.

### Formularze proponowane przez asystenta AI

Asystent AI widzi tylko formularze, które są **aktywne** i mają zaznaczoną opcję **Available to the AI assistant**, a CRM sprawdza tę flagę ponownie, gdy asystent prosi o otwarcie formularza. Włączaj ją tylko dla formularzy, które można bezpiecznie pokazać bez udziału agenta, na przykład prośby o oddzwonienie. Formularze zapisujące dane w rekordach CRM (*Save to Contact/Lead*, *Identify customer in CRM*) lepiej zostawić agentom.
