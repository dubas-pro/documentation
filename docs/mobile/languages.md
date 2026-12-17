# Languages

The app has no language of its own that is independent of EspoCRM. It speaks the language of **your CRM user**: module names, field labels, option values, messages and formats all come from your EspoCRM instance, exactly as in the browser.

## :material-translate: Where the language comes from

- The language is read from the user's EspoCRM preferences. If the user has none, the instance's default language is used, and finally the language chosen on the sign-in screen.
- Because the translations come from the server, **your own customizations show up too**: renamed modules, custom fields and custom option values appear with the labels you defined in EspoCRM.
- The menus, dialogs and buttons of the app itself follow the same language. The few app-only texts that EspoCRM does not provide (for example in settings) are translated into Polish and English.

## :material-translate: Different languages for different accounts

Language belongs to the CRM user, so every account can have its own language. You can work in English on a client's instance and in Polish on your company's one, and the app switches the whole interface when you switch accounts. It also keeps the translations of each language in its cache, so switching is fast.

## :material-translate: Changing the language

Settings → Language → **App and CRM language** shows every language available in EspoCRM, each in its own name. After you choose one:

1. The app saves it in the preferences of your CRM user on the server.
2. The translations for that language are downloaded and the interface restarts in it.

!!! note
    Since the language is stored in your EspoCRM user, **the same change applies to the web version of EspoCRM** for that user. This is intentional: you see the same language everywhere. If you want the app and the browser to differ, use a separate user for the app.

On the sign-in screen you can pick a language before you sign in. After signing in, the user's own language takes over.

## :material-file-export-outline: Formats

Dates, times, numbers, currencies, names and addresses follow your **EspoCRM preferences** (date format, time format, decimal and thousand separators, default currency), not the phone's region settings. A record looks the same in the app and in the browser.

Times are stored by the server in UTC and shown in the **time zone of your device**, so a meeting at 10:00 in the browser appears at the right local time on the phone.
