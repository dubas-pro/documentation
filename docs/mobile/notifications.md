# Notifications

## :material-cellphone: In the app

The bell on every top bar shows the unread count. While the app is visible, the count is polled at the interval from
your EspoCRM settings (at least every 30 seconds).

The list understands assignments, posts, mentions, status changes, reactions, received e-mails and system messages.
Notifications are recognized by their data as well as their type, so custom and e-mail notifications read correctly.
Tap one to open its record. **Mark all as read** is in the top bar.

### Grouped notifications

If you turned on "group notifications" in EspoCRM, a group is shown as a single row (for example "3 new e-mails").
Tap it to expand the notifications inside; each opens its record.

## :material-android: Android notifications

A background job checks **every** signed-in account about every 15 minutes, even when the app is closed, and posts
one Android notification per account when its unread count grows.

- Private on the lock screen; with several accounts the notification names the account and uses its color.
- Settings → Notifications: master switch, **hide content** (generic text only), a switch per account and a **test
  notification** button. Android 13 and newer asks for the notification permission.
- Notifications never contain record content, only a count and the account name.
- The job is scheduled again after a reboot.

!!! note
    Instant delivery would need a permanent foreground service. The app deliberately uses the 15-minute job.
