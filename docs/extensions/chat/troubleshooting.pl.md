---
title: Rozwiązywanie problemów – Dubas Chat
description: Najczęstsze problemy z Dubas Chat i sposoby ich rozwiązania.
authors:
    - dubas s.c.
---

# Rozwiązywanie problemów

## :material-eye-off-outline: Widżet nie pojawia się na stronie

- Dodaj domenę strony w polu **Allowed domains** widżetu. Pusta lista blokuje osadzanie wszędzie.
- Sprawdź, czy widżet jest **Active** i czy **Offline mode** nie jest ustawiony na *Hide widget* poza godzinami pracy.
- Otwórz konsolę przeglądarki. Błąd `frame-ancestors` oznacza, że domena nie jest dozwolona.

## :material-square-outline: Białe tło wokół widżetu { #white-background-around-the-widget }

Przeglądarki rysują nieprzezroczyste tło za elementem iframe, gdy schemat kolorów strony i ramki się różni. Aktualne wersje ustawiają zgodny schemat, więc oznacza to, że strona nadal wczytuje stary `loader.js`:

1. Sprawdź, co jest serwowane: `curl -s https://crm.example.com/client/custom/modules/dubas-chat/widget/loader.js | grep -o "color-scheme:[a-z]*"` powinno zwrócić `color-scheme:light`.
2. Jeśli zwraca inną wartość, wyczyść `loader.js` w CDN lub dodaj `?v=<number>` do adresu URL skryptu ładującego w kodzie osadzenia.

## :material-update: Zmiany nie są widoczne po aktualizacji

- Uruchom **Przebuduj** i **Wyczyść pamięć podręczną**, a następnie odśwież przeglądarkę z pominięciem pamięci podręcznej.
- Zrestartuj PHP-FPM, aby wyczyścić OPcache (Docker: `docker compose restart <app-service>`).
- Wyczyść `loader.js` w CDN (zobacz [Osadzanie](embedding.md#caching-and-cdn)).

## :material-speedometer-slow: Cały CRM zwolnił

Long polling zajmuje procesy PHP. Sprawdź `pm.max_children` w puli PHP-FPM i ustaw `dubasChatLongPoll` na `0` albo powiększ pulę. Zobacz [Konfiguracja](configuration.md#real-time-updates-and-performance).

## :material-account-question-outline: Odwiedzający nie są widoczni w konsoli

- Włącz **Track visitors** w widżecie i odśwież stronę z widżetem.
- Upewnij się, że jesteś agentem tego widżetu.
- Jeśli CRM działa za proxy, skonfiguruj [zaufane serwery proxy](configuration.md#trusted-proxies). W przeciwnym razie wszyscy odwiedzający mają jeden adres IP i szybko przekraczają limity żądań.

## :material-timer-off-outline: „Your chat session has expired”

Sesja odwiedzającego została unieważniona lub rozmowa została zamknięta. Odwiedzający może rozpocząć nową rozmowę. Jeśli dzieje się to od razu przy każdej rozmowie, sprawdź, czy CRM jest aktualny i czy `siteUrl` odpowiada adresowi używanemu w przeglądarce.

## :material-robot-confused-outline: Asystent AI nie odpowiada

- Sprawdź log wykonań w n8n. Odrzucony podpis zwykle oznacza, że sekret w n8n różni się od **HMAC secret** w widżecie, węzeł Webhook w n8n nie przekazuje surowej treści żądania albo zegary obu serwerów różnią się o więcej niż 5 minut.
- CRM czeka 25 sekund. W przypadku wolnych workflow użyj [asynchronicznego callbacku](ai-assistant.md#asynchronous-replies).
- n8n w sieci prywatnej wymaga ustawienia `dubasChatAllowPrivateWebhooks`.
- Sprawdź w `data/logs` wpisy `DubasChat n8n`.

## :material-hook-off: Mój hook się nie uruchamia

- Po dodaniu hooka uruchom **Wyczyść pamięć podręczną**; EspoCRM przechowuje listę hooków w pamięci podręcznej.
- Sprawdź, czy przestrzeń nazw i nazwa klasy odpowiadają ścieżce pliku oraz czy żadna inna klasa hooka dla `ChatConversation` nie ma tej samej krótkiej nazwy klasy.
- Poszukaj wpisów `DubasChat event` w `data/logs`. Wyjątki z hooków są tam przechwytywane i logowane.
- Pamiętaj, że przy domyślnym poziomie logowania komunikaty `info` nie są zapisywane.
- Sprawdź pola rozmowy `lifecycleEvent` i `lifecycleEventAt`, aby zobaczyć, które zdarzenie zostało zarejestrowane jako ostatnie.

## :material-alert-outline: „Content Security Policy … worker-src 'none'” w konsoli przeglądarki

Ta polityka w trybie report-only nie jest wysyłana przez EspoCRM ani Dubas Chat; zwykle pochodzi z reguły proxy lub CDN. Niczego nie blokuje. Aby usunąć ostrzeżenie, zezwól w tej polityce na `worker-src 'self'`.

## :material-bell-off-outline: Powiadomienia push nie docierają

- Włącz je przyciskiem dzwonka w konsoli i zezwól na powiadomienia w przeglądarce.
- Powiadomienia push wymagają HTTPS i przeglądarki obsługującej service workery.
