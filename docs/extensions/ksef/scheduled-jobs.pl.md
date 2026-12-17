## :material-book-clock-outline: Dostępne zadania harmonogramu

Ta sekcja opisuje zadania harmonogramu (zadania cron) dostarczane przez integrację KSeF, aby pomóc w zarządzaniu i utrzymaniu danych systemowych.

---

## :material-calendar-clock: Konfiguracja zadań harmonogramu

Integracja KSeF udostępnia następujące zadania harmonogramu, które można skonfigurować w systemie:

### `GetInvoicesFromKsef`

To zadanie zbiera wszystkie aktywne profile KSeF i planuje pobieranie wydatków dla każdego z nich. Uruchamiane jest okresowo, aby utrzymywać dane faktur zsynchronizowane z systemem KSeF.

### `DailyFetchOfExpenses`

To zadanie codziennie pobiera wydatki z KSeF, zapewniając regularną aktualizację rekordów wydatków z usługi KSeF.

### `SendPendingOfflineDocuments`

Widoczne jako **Dosyłanie dokumentów offline24 do KSeF**. Co 15 minut wysyła do KSeF faktury i faktury korygujące wystawione w [trybie offline](./offline.md) oraz przypomina o zbliżającym się terminie. Zadanie jest tworzone automatycznie podczas instalacji rozszerzenia – upewnij się, że pozostaje **Aktywne**.

---

## :material-calendar-clock: Zadania w tle

Integracja KSeF wykorzystuje zadania w tle do przetwarzania różnych operacji:

### `MonitorJob`

Po wystawieniu faktury to zadanie monitoruje, czy wystawienie zakończyło się sukcesem, czy też utknęło. Jeśli wystawienie utknie, automatycznie anuluje operację i pozwala użytkownikowi ponownie wystawić fakturę.

### `CreateInvoiceInKsef`

To zadanie tworzy fakturę przez cron po kliknięciu przez użytkownika opcji „Wystaw przez KSeF”. Obsługuje asynchroniczne przetwarzanie tworzenia faktury w systemie KSeF.

### `FetchExpensesAfterProfileCreation`

To zadanie umożliwia pobieranie faktur podczas tworzenia profilu KSeF, na podstawie parametru `fetchSince`. Umożliwia natychmiastową synchronizację historycznych danych wydatków podczas inicjalizacji profilu.

### `GeneratePackageWithDocuments`

Po kliknięciu przez użytkownika opcji „Eksportuj faktury” w profilu KSeF to zadanie odpowiada za zebranie i spakowanie dokumentów, łącznie z potwierdzeniami UPO. Powiadamia użytkownika po zakończeniu procesu eksportu. Zobacz, [co zawiera pakiet](./download-documents.md).

### `GetInvoicesFromKsef`

To zadanie zbiera wszystkie aktywne profile i planuje pobieranie wydatków dla każdego z nich, zapewniając pełną synchronizację faktur we wszystkich profilach.

### `GetInvoicesFromSingleKsefProfile`

To zadanie pobiera faktury z pojedynczego, określonego profilu KSeF, umożliwiając w razie potrzeby synchronizację celowaną.

### `MigrateExpensesToBills`

*Od wersji 4.0.0.* Dodawane do kolejki raz po instalacji. Samo niczego nie przenosi: dzieli stare Wydatki do przeniesienia na paczki po 10 i dla każdej paczki dodaje do kolejki zadanie `MigrateExpenseChunk`. Do kolejki trafiają też wydatki już przeniesione, żeby zsynchronizować ich kwoty, statusy i numery. Nie wymaga własnego harmonogramu. Zobacz [Przeniesienie starych wydatków](./purchases.md#przeniesienie-starych-wydatkow).

### `MigrateExpenseChunk`

*Od wersji 4.0.0.* Przenosi jedną paczkę (do 10) starych Wydatków do wydatków i korekt wydatków. Każda paczka to osobne zadanie, więc przy dużych bazach migracji nie zabraknie pamięci. Dopóki paczki czekają w kolejce albo są w trakcie, `MigrateExpensesToBills` nie dodaje nowych.
