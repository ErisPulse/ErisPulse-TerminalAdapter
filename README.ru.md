[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-TerminalAdapter" />

# ErisPulse-TerminalAdapter

**Адаптер ErisPulse Terminal — терминал как чат, без настройки**

<p>
  <a href="https://github.com/ErisPulse/ErisPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/adapter.svg" alt="ErisPulse">
</p>

</div>

---

## Возможности

- **Без настройки** — не нужны аккаунт платформы или token: установите и запускайте
- **Одна строка — одно сообщение** — каждая строка, введённая в терминале, становится личным сообщением и напрямую запускает обработчики команд / модулей
- **Ответы выводятся в stdout** — ответы бота через SendDSL печатаются с префиксом `[Bot]`
- **Стандартные действия работают** — `get_user_info` / `get_self_info` / `get_friend_list` возвращают тестовые данные, поэтому стандартные действия фреймворка продолжают работать
- **Читаемое отображение** — нетекстовые сегменты (изображение / голос / файл / упоминание ...) отображаются как читаемые заполнители
- **Поддержка i18n** — сообщения приветствия / завершения / подсказки следуют языку `i18n` фреймворка

## Установка

```bash
pip install ErisPulse-TerminalAdapter
```

Требуется ErisPulse >= 2.7.1 (мягкая зависимость — pip не устанавливает фреймворк автоматически).

## Конфигурация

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

| Поле | По умолчанию | Описание |
|------|---------|-------------|
| `bot_id` | `terminal_bot` | ID пользователя бота |
| `bot_name` | `TerminalBot` | Ник бота |
| `user_id` | `terminal_user` | ID тестового пользователя (пользователь терминала, общающийся с ботом) |
| `user_name` | `User` | Ник тестового пользователя |
| `prompt` | `> ` | Приглашение ввода |
| `reply_prefix` | `[Bot] ` | Префикс каждой строки ответа бота (пусто — без префикса) |
| `echo_input` | `false` | Эхо ввода пользователя (полезно при передаче через конвейер) |

Адаптер регистрируется под именем платформы `terminal` и предоставляет один сеанс личного чата (групп нет).

## Использование

После `epsdk run` терминал становится чатом:

```
> 终端适配器已启动。直接输入消息即可与 Bot 对话，Ctrl+C 或 EOF 退出。
> 输入 /help 查看可用命令。

> /hello
[Bot] Hello, User!
> ping
[Bot] ...
```

Входные данные можно подать через конвейер — удобно для автоматизированного тестирования:

```bash
echo "/hello" | epsdk run main.py
```

Нетекстовые сегменты отображаются как заполнители (`[image: url]`, `[voice: url]`, `@user_id`, ...). Действия, связанные с группами, не поддерживаются (в терминале нет групп).

## Примечания

- `stdin` читается в отдельном потоке, поэтому при завершении чтения цикл возвращается только после следующей строки или EOF (Ctrl+D / Ctrl+Z).
- Сообщения приветствия / завершения / подсказки следуют языковой настройке `i18n` фреймворка.

---

<div align="center">

**Ссылки** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [Документация](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-TerminalAdapter/issues)

</div>