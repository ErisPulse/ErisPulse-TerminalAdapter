[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-TerminalAdapter" />

# ErisPulse-TerminalAdapter

**ErisPulse Terminal adapter — the terminal is the chat, zero-config**

<p>
  <a href="https://github.com/ErisPulse/ErisPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/adapter.svg" alt="ErisPulse">
</p>

</div>

---

## Features

- **Zero config** — no platform account or token needed, install and run
- **One line, one message** — every line typed in the terminal becomes a private message that triggers command / module handlers
- **Replies printed to stdout** — the bot's SendDSL replies are printed with a `[Bot]` prefix
- **Standard actions work** — `get_user_info` / `get_self_info` / `get_friend_list` return mock data so framework standard actions keep working
- **Readable rendering** — non-text segments (image / voice / file / mention ...) render as readable placeholders
- **i18n aware** — welcome / goodbye / hint messages follow the framework's `i18n` language

## Install

```bash
pip install ErisPulse-TerminalAdapter
```

Requires ErisPulse >= 2.7.1 (soft dependency — pip does not install it automatically).

## Configuration

`config.toml`:

```toml
[TerminalAdapter]
bot_id = "terminal_bot"
bot_name = "TerminalBot"
user_id = "terminal_user"
user_name = "User"
prompt = "> "
reply_prefix = "[Bot] "
echo_input = false
```

| Field | Default | Description |
|------|---------|-------------|
| `bot_id` | `terminal_bot` | Bot user ID |
| `bot_name` | `TerminalBot` | Bot nickname |
| `user_id` | `terminal_user` | Mocked user ID (the terminal user chatting with the bot) |
| `user_name` | `User` | Mocked user nickname |
| `prompt` | `> ` | Input prompt |
| `reply_prefix` | `[Bot] ` | Prefix prepended to each bot reply line (empty for none) |
| `echo_input` | `false` | Echo user input (useful for piped input) |

The adapter registers under platform name `terminal` and exposes a single private-chat session (no groups).

## Usage

After `epsdk run`, the terminal becomes the chat:

```
> Terminal adapter started. Type a message to chat with the Bot. Ctrl+C / EOF to quit.
> Use /help to list commands.

> /hello
[Bot] Hello, User!
> ping
[Bot] ...
```

You can also pipe input in, which is handy for automated testing:

```bash
echo "/hello" | epsdk run main.py
```

Non-text segments render as placeholders (`[image: url]`, `[voice: url]`, `@user_id`, ...). Group-related actions are unsupported (no groups in a terminal).

## Notes

- `stdin` is read in a worker thread, so on shutdown the reader only returns after the next line or EOF (Ctrl+D / Ctrl+Z).
- Welcome / goodbye / hint messages follow the framework's `i18n` language setting.

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [Documentation](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-TerminalAdapter/issues)

</div>