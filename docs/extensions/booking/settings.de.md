---
title: Einstellungen – Dubas Booking
description: Globale Einstellungen von Dubas Booking in data/config.php, Ratenbegrenzungen und Übersetzungen.
authors:
    - dubas s.c.
---

# Einstellungen

Globale Einstellungen werden unter dem Schlüssel `dubasBooking` in `data/config.php` festgelegt. Ergänzen Sie nur die Schlüssel, die Sie ändern möchten:

```php
'dubasBooking' => [
    'termsUrl' => 'https://example.com/terms',
    'privacyUrl' => 'https://example.com/privacy-policy',
    'publicBaseUrl' => 'https://book.example.com',
],
```

Änderungen werden sofort wirksam.

## :material-tune: Allgemeine Einstellungen

| Schlüssel | Standard | Beschreibung |
|---|---|---|
| `termsUrl`, `privacyUrl` | – | Links zu Ihren AGB und Ihrer Datenschutzerklärung. |
| `publicBaseUrl` | – | Ihre eigene Buchungsdomain, siehe [Website und Links](website-and-links.md#your-own-domain). |
| `companyName` | – | Absendername in E-Mails und Organisator in Einladungen. |
| `accentColor` | – | Standard-Akzentfarbe aller Formulare. |
| `timeZone` | Zeitzone von EspoCRM | Zeitzone der Arbeits- und Buchungszeiten. |
| `minNoticeHours` | `12` | Standardvorlaufzeit (ein Buchungstyp kann sie überschreiben). |
| `horizonDays` | `60` | Standardanzahl der Tage, für die Termine im Voraus angeboten werden. |
| `stepMinutes` | `30` | Abstand der Startzeiten, z. B. `15` für 9:00, 9:15, 9:30… |
| `titlePrefixFlexible`, `titlePrefixAsap` | polnische Texte | Namenspräfix von Rückrufanfragen – die Standardwerte sind polnische Texte; ersetzen Sie sie durch eigene (z. B. deutsche) Texte. |
| `leadSource` | `Web Site` | Quelle neu angelegter Leads. |
| `manageLinkDays` | `180` | Gültigkeit der Self-Service-Links für Kunden. |
| `manageMinNoticeHours` | `2` | Kunden können eine Buchung nicht später als so viele Stunden vor Beginn ändern. |
| `checkEmailDomain` | `true` | Lehnt E-Mail-Adressen ab, deren Domain keine E-Mails empfangen kann. |
| `captcha` | integriert | Captcha-Anbieter für alle Formulare, z. B. `['provider' => 'turnstile', 'siteKey' => '…', 'secretKey' => '…']`. |

Die Arbeitszeiten stammen aus dem **Arbeitszeitkalender** von EspoCRM. Wenn Sie ihn nicht verwenden, setzen Sie `workHours`, z. B. `1 => ['08:00', '16:00']` für Montag.

## :material-ip-network-outline: Client-IP hinter einem Proxy { #client-ip-behind-a-proxy }

Läuft EspoCRM hinter einem Reverse Proxy oder Cloudflare, teilen Sie der Erweiterung mit, wo sie die tatsächliche IP-Adresse des Kunden findet:

```php
'ipHeader' => 'X-Forwarded-For',
'trustedProxies' => ['203.0.113.10'],
```

Ohne diese Einstellung teilen sich alle Kunden die IP-Adresse des Proxys und damit auch dessen Ratenbegrenzung. Fügen Sie hinter Cloudflare die IP-Bereiche von Cloudflare zu `trustedProxies` hinzu.

## :material-speedometer: Ratenbegrenzungen { #rate-limits }

Öffentliche Seiten sind vor Missbrauch geschützt:

| Schlüssel | Standard | Grenze |
|---|---|---|
| `rateLimitPerHour` | `5` | Erfolgreiche Buchungen pro IP-Adresse und Stunde. |
| `rateLimitEmailPerDay` | `3` | Erfolgreiche Buchungen pro E-Mail-Adresse und Tag. |
| `rateLimitWhitelist` | – | IP-Adressen ohne Begrenzung, z. B. Ihr Büro oder für Tests. |

`0` deaktiviert eine Begrenzung. Ist eine Grenze erreicht, sieht der Kunde die Meldung „Too many attempts“.

## :material-translate: Sprachen und Texte

Die Buchungsseite, die Self-Service-Seite und die E-Mails der Erweiterung sind auf **Polnisch** und **Englisch** verfügbar. Die Sprache richtet sich nach dem Browser des Kunden, sofern das Formular oder der Link sie nicht vorgibt.

| Was | Wo Sie es ändern |
|---|---|
| Texte und Meldungen der Buchungsseite | **Administration → Label-Manager**, Bereich *Booking*. |
| Optionen von „What is it about“ | **Entitäten-Manager → Booking Type → Feld `reasons`**. |
| Titel und Texte des Formulars | Im Datensatz des Buchungsformulars. |
| Von der Erweiterung gesendete E-Mails | **Administration → Vorlagen-Manager**. |

!!! tip "Zweisprachige Website"
    Die Texte eines Formulars sind in einer Sprache. Für eine zweisprachige Website legen Sie zwei Formulare an (z. B. `contact` und `contact-en`) und erzwingen die Sprache im Einbettungscode.
