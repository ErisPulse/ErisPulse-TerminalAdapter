[English](platform-features.en.md) | [简体中文](platform-features.md) | [繁體中文](platform-features.zh-TW.md) | [日本語](platform-features.ja.md) | [Русский](platform-features.ru.md)

# Terminal Platform Features

TerminalAdapter uses the command line's standard input/output as the message channel: each line typed in the terminal is one private message, and bot replies are printed to stdout. Intended for local development and debugging.

---

## Document Info

- Module version: 1.2.6
- Maintainer: ErisPulse
- Last updated: 2026-12-11

## Basics

- Platform: local terminal (stdin/stdout), no network communication
- Adapter name: TerminalAdapter
- Multi-account: not supported (single account)
- Session types: private only; no group sessions
- Chain modifiers: `.At()` / `.AtAll()` / `.Reply()` etc. supported (rendered as text markers)
- Event source: `sys.stdin.readline` line by line; EOF ends the read loop

## Configuration

| Key | Type | Default | Semantics | Required |
|----|------|--------|------|------|
| `bot_id` | string | `terminal_bot` | Bot user ID (event `self.user_id`) | No |
| `bot_name` | string | `TerminalBot` | Bot nickname | No |
| `user_id` | string | `terminal_user` | Mocked user ID (event `user_id`) | No |
| `user_name` | string | `User` | Mocked user nickname | No |
| `prompt` | string | `> ` | Input prompt | No |
| `reply_prefix` | string | `[Bot] ` | Prefix for bot reply lines (empty = none) | No |
| `echo_input` | bool | `false` | Echo user input (piped-input scenarios) | No |

## Platform Extension Fields (Events)

Message events converted from terminal input always carry, in addition to the standard fields:

| Field | Type | Semantics | Required when |
|------|------|------|----------|
| `terminal_raw` | object | Raw input, fixed as `{"text": "<input line>"}` | Always on message events |
| `terminal_raw_type` | string | Raw source type, fixed as `stdin_line` | Always on message events |

### Message events (`type=message`)

| Field | Type | Semantics | Required |
|------|------|------|----------|
| `id` | string | Event ID (UUID) | Yes |
| `time` | int | Event timestamp (seconds) | Yes |
| `message_id` | string | Message ID (UUID) | Yes |
| `detail_type` | string | Fixed `private` | Yes |
| `platform` / `self.platform` | string | Fixed `terminal` | Yes |
| `self.user_id` / `self.user_name` | string | Config `bot_id` / `bot_name` | Yes |
| `user_id` / `user_name` | string | Config `user_id` / `user_name` | Yes |
| `message` | array | Single `text` segment (the input line verbatim) | Yes |
| `alt_message` | string | The input line verbatim | Yes |

### Meta events

`start()` reports `connect`, `shutdown()` reports `disconnect` (`bot_id` is the configured `bot_id`); no heartbeat is produced.

### Unsupported behavior

- No `notice` / `request` events; no groups, no media upload, no message recall
- Empty input lines are ignored; EOF ends the read loop (no event produced)

## Send Capabilities (Send DSL)

`Raw_ob12` renders message segments as text printed to stdout; each output line is prefixed with `reply_prefix`. Media segments only output placeholder markers; no file content is transferred.

| Segment type | Rendered result | Unsupported behavior |
|--------|----------|------------|
| `text` | Verbatim | — |
| `image` | `[image: file]` | No image transfer, marker only |
| `audio` | `[voice: file]` | No audio playback, marker only |
| `video` | `[video: file]` | No video transfer, marker only |
| `file` | `[file: file (filename)]` (parentheses omitted when no filename) | No file transfer, marker only |
| `mention` | `@user_id` | Text marker only |
| `mention_all` | `@all` | Text marker only |
| `reply` | `[reply:message_id]` | Text marker only |
| `node` (merged forward) | Degraded to "nickname: body" plain text (multi-line output) | No rich-text folding |
| Other segment types | `[type]` placeholder | No semantics for that segment |

Byte-typed field values (`bytes`/`bytearray`) render as `<binary N bytes>`.

## API Actions

| Action | Parameters (required) | Semantics | Unsupported behavior |
|------|------------------|------|------------|
| `get_status` | None | Returns `enabled` (running) and `boot_time` | — |
| `get_version` | None | Returns `impl` / `version` / `onebot_version` (v12) | — |
| `get_supported_actions` | None | Returns the list of supported action names (the 9 supported actions below; 10002 actions are not listed) | — |
| `get_self_info` | None | Returns configured `bot_id` / `bot_name` | — |
| `get_user_info` | `user_id` (optional, defaults to the configured mocked user) | Returns the bot nickname when the target is the bot, otherwise the configured mocked user | — |
| `get_friend_list` / `get_user_list` | None | Returns only the single mocked user | — |
| `get_group_list` | None | Fixed empty list | — |
| `send_message` | Message parameters | Returns the generated `message_id` (actual sending goes through the Send DSL) | — |
| `get_group_info` / `get_group_member_info` / `get_group_member_list` | — | — | Returns `10002` (no groups in a terminal) |
| `delete_message` | — | — | Returns `10002` (cannot recall) |
| Other endpoints | — | — | Returns `10002` |

Action declaration policy: `get_supported_actions` returns the `SUPPORTED_ACTIONS` constant (9 supported actions);
`get_group_info` / `get_group_member_info` / `get_group_member_list` / `delete_message`
explicitly return 10002 and, like the fallback 10002, are not listed in the declaration. All actions are answered locally via `call_api`, with no network dependency.