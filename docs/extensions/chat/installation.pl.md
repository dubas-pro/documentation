---
title: Instalacja – Dubas Chat
description: Instalacja, aktualizacja i odinstalowanie Dubas Chat oraz nadawanie dostępu agentom.
authors:
    - dubas s.c.
---

# Instalacja

## :material-package-variant-closed: Instalacja paczki

1. Przejdź do **Administracja → Rozszerzenia**.
2. Wgraj paczkę `dubas-chat-x.y.z.zip` i kliknij **Instaluj**.
3. Przejdź do **Administracja → Przebuduj**, a następnie **Administracja → Wyczyść pamięć podręczną**.
4. Odśwież przeglądarkę z pominięciem pamięci podręcznej (Ctrl+Shift+R).

Instalator tworzy zaplanowane zadanie **DubasChat: close stale conversations**, uruchamiane co 5 minut. Upewnij się, że cron EspoCRM działa. W przeciwnym razie nieaktywne rozmowy nie będą zamykane, a zasady retencji danych nie będą stosowane.

!!! warning "Ręczne podmienianie plików"
    Jeśli aktualizujesz rozszerzenie, kopiując pliki zamiast instalować paczkę, instalator się nie uruchamia. Utwórz wtedy zaplanowane zadanie samodzielnie w **Administracja → Zaplanowane zadania**: zadanie `DubasChatCloseStale`, harmonogram `*/5 * * * *`.

## :material-account-key-outline: Dostęp dla agentów { #give-agents-access }

Dostęp do Chat Console kontroluje zakres **Chat Console** w rolach.

1. Otwórz **Administracja → Role** i edytuj rolę używaną przez agentów.
2. Włącz zakres **Chat Console**.
3. Dodaj każdego agenta do panelu **Agents** w każdym widżecie, który ma obsługiwać. Administratorzy widzą wszystkie widżety.

!!! tip "Ogranicz dostęp do rekordów"
    Agenci nie potrzebują w roli dostępu do encji *Chat Conversation*, *Chat Message*, *Chat Participant* ani *Chat Visitor*. Konsola ma własne mechanizmy kontroli oparte na przynależności do widżetu. Nadanie w roli dostępu „wszystkie” do tych encji pozwala użytkownikom odczytać każdą rozmowę przez REST API, dlatego pozostaw je na „nie”, chyba że potrzebujesz raportów.

## :material-server-network: Za reverse proxy

Jeśli EspoCRM działa za reverse proxy, w sieci kontenerów lub za Cloudflare, skonfiguruj zaufane serwery proxy, aby czat widział rzeczywisty adres IP odwiedzającego. Zobacz [Konfiguracja](configuration.md#trusted-proxies).

## :material-update: Aktualizacja

1. Zainstaluj nową paczkę na poprzedniej wersji.
2. Uruchom **Przebuduj** i **Wyczyść pamięć podręczną**.
3. Jeśli używasz PHP-FPM z OPcache, zrestartuj PHP-FPM (w Dockerze: `docker compose restart <app-service>`).
4. Jeśli Twoja strona działa za CDN, wyczyść zapisany w pamięci podręcznej plik `loader.js` lub zmień jego parametr `?v=` w kodzie osadzenia. Zobacz [Osadzanie](embedding.md#caching-and-cdn).

Skrypty widżetu `widget.js` i `widget.css` są wersjonowane automatycznie i nie wymagają czyszczenia.

## :material-delete-outline: Odinstalowanie

Odinstalowanie usuwa zaplanowane zadanie i katalog `data/cache/dubas-chat`. Ustawienia zapisane w `data/config.php` (na przykład klucze powiadomień push) są zachowywane, aby po ponownej instalacji istniejące subskrypcje push nadal działały.
