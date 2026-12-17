# Wyszukiwanie i skanowanie

## :material-magnify: Wyszukiwarka globalna

![Wyszukiwanie](screenshots/09-search.png#only-light){ align=right width=220 }
![Wyszukiwanie](screenshots/dark/09-search.png#only-dark){ align=right width=220 }

Lupa na każdym górnym pasku otwiera wyszukiwanie we wszystkich modułach, które możesz czytać. Wyniki pojawiają się z
opóźnieniem podczas pisania i pokazują ikonę oraz nazwę modułu. Dotknij wyniku, aby otworzyć rekord.

## :material-barcode-scan: Skaner kodów kreskowych i QR

Przycisk skanera w polu wyszukiwania (lub akcja **Skanuj kod**) otwiera skaner kodów Google. Zeskanowana wartość jest
wyszukiwana od razu.

- Wymaga usług Google Play, ale nie uprawnienia do aparatu dla aplikacji.
- **Ustawienia → Dane → Szukaj fragmentu zeskanowanego kodu**: gdy włączone, wartość jest wyszukiwana jako `%wartość%`,
  czyli może być dowolną częścią tekstu. Gdy wyłączone, dopasowanie jest od początku, tak jak domyślnie robi filtr
  tekstowy EspoCRM.
