[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-TerminalAdapter" />

# ErisPulse-TerminalAdapter

**ErisPulse 終端適配器 — 命令列即聊天，零配置開發調試**

<p>
  <a href="https://github.com/ErisPulse/ErisPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/adapter.svg" alt="ErisPulse">
</p>

</div>

---

## 特性

- **零配置即用** —— 不需要註冊任何平台帳號、不需要 token，裝上就能跑
- **一行一訊息** —— 終端裡每輸入一行即一條私聊訊息，直接觸發命令 / 模組處理器
- **回覆即列印** —— Bot 透過 SendDSL 回覆的內容帶 `[Bot]` 前綴列印到 stdout
- **標準動作可用** —— `get_user_info` / `get_self_info` / `get_friend_list` 等返回模擬資料，框架標準動作照常運作
- **多段渲染** —— 非文字訊息段（圖片 / 語音 / 檔案 / @ 等）渲染成可讀佔位符
- **i18n 跟隨** —— 歡迎語 / 退出語跟隨框架 `i18n` 語言設定

## 安裝

```bash
pip install ErisPulse-TerminalAdapter
```

需要 ErisPulse >= 2.7.1（軟依賴——pip 安裝本套件時不會自動安裝框架）。

## 配置

`config.toml`：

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

| 欄位 | 預設值 | 說明 |
|------|--------|------|
| `bot_id` | `terminal_bot` | Bot 的使用者 ID |
| `bot_name` | `TerminalBot` | Bot 暱稱 |
| `user_id` | `terminal_user` | 模擬使用者的 ID（與 Bot 對話的終端使用者）|
| `user_name` | `User` | 模擬使用者暱稱 |
| `prompt` | `> ` | 輸入提示符 |
| `reply_prefix` | `[Bot] ` | Bot 回覆的行前綴（留空則不加前綴）|
| `echo_input` | `false` | 是否回顯使用者輸入（管線輸入場景下開啟）|

適配器註冊的平台名為 `terminal`，只有一個私聊會話，沒有群組概念。

## 使用

`epsdk run` 啟動後，終端就是聊天視窗：

```
> 終端適配器已啟動。直接輸入訊息即可與 Bot 對話，Ctrl+C 或 EOF 退出。
> 輸入 /help 查看可用命令。

> /hello
[Bot] Hello, User!
> ping
[Bot] ...
```

也可以透過管線餵入，便於自動化測試：

```bash
echo "/hello" | epsdk run main.py
```

非文字訊息段會渲染成佔位符（`[image: url]`、`[voice: url]`、`@user_id` 等）。群組相關操作不支援（終端無群組）。

## 說明

- `stdin` 在獨立執行緒中讀取，關閉時需等到下一行或 EOF（Ctrl+D / Ctrl+Z）才會退出。
- 歡迎語 / 退出語 / 提示語跟隨框架 `i18n` 語言設定。

---

<div align="center">

**相關** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [文件](https://www.erisdev.com) · [問題回饋](https://github.com/ErisPulse/ErisPulse-TerminalAdapter/issues)

</div>