---
title: Team Chat and Portal – Dubas Chat
description: Internal team chat for employees and messaging and live support for EspoCRM portal users.
authors:
    - dubas s.c.
---

# Team chat and portal messages

Besides the customer chat, Dubas Chat includes an internal **team chat** for employees. It is available in the **Team** tab of the Chat Console and in **Internal Messages**. Portal users can optionally use it too.

## :material-account-group-outline: Access for employees

Grant these scopes in roles:

| Scope | Allows |
|---|---|
| Team chat | Using the team chat. |
| Team chat: create threads | Creating new group threads. |
| Team chat: edit and delete | Editing and deleting own messages within the edit window. |
| Internal Message | The *Internal Messages* tab. |

Messages can be edited for `dubasChatTeamEditMinutes` minutes (default 15). Files up to `dubasChatTeamUploadMb` MB (default 10) can be attached and are scanned by ClamAV when configured. Messages can reference CRM records.

## :material-message-text-outline: Conversations and messages

- **Direct messages:** one permanent conversation per pair of users.
- **Group threads:** numbered threads (for example `#12`) with their own icon, color, avatar and background. Threads have owners and members; the last owner cannot be removed.
- **Thread lifecycle:** close, reopen and mute threads. Each user can archive a thread; it comes back automatically when a new message arrives.
- **Formatting:** Markdown with bold, italic, strikethrough, code, links, lists and quotes, plus keyboard shortcuts (Ctrl+B, Ctrl+I, Ctrl+K, Ctrl+E).
- **@mentions** with a separate unread counter.
- **Replies and permalinks** to individual messages.
- **Edit history:** edited messages keep their revision history for administrators; deleted messages are soft-deleted.
- **Read receipts and typing indicators:** sent (✓) and read (✓✓).
- **Side panels** with a gallery of shared media and documents and the CRM records referenced in the thread.

## :material-account-lock-outline: Access for portal users

Portal users need the **Internal Message** scope in their portal role and the user field **Team chat**:

| Value | Portal user can message |
|---|---|
| None | Nobody (default). |
| With staff | Employees marked **Visible to portal**. |
| With staff and own company | As above, plus portal users of the same Account who have the same level. |

Fields on employee accounts:

| Field | Effect |
|---|---|
| Visible to portal | Portal users with team chat access can find and message this person. |
| Portal sees my read receipts | Portal users see ✓✓ when this person has read their message. Otherwise they see only "Sent". |

The **Team chat** field has no effect on employee accounts; their access comes from roles.

## :material-lifebuoy: Customer support in the portal

A widget with **Available in portals** lets portal users start a support conversation from the *Messages* tab. They are verified automatically and linked to their Contact and Account. With **Keep support chat history** enabled on the portal user, finished conversations stay visible in their archive (read only).

Support conversations from the portal appear in the Chat Console labelled **Portal**, with all the usual tools. In the portal, an active support conversation is pinned at the top of the list with a *Live* badge. Knowledge base articles open in an in-page, sandboxed reader without scripts.

## :material-link-lock: Record links in the portal

When a link to a CRM record appears in a portal conversation (team chat or support chat), the portal user sees the record name linking to the portal view only if their portal role allows them to read that record. Otherwise the link is shown as *No access*, so internal CRM addresses never reach customers.
