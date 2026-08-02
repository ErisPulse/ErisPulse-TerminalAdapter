[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-TerminalAdapter" />

# ErisPulse-TerminalAdapter

**ErisPulse 终端适配器 — 命令行即聊天，零配置开发调试**

<p>
  <a href="https://github.com/ErisPulse/ErisPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/adapter.svg" alt="ErisPulse">
</p>

</div>

---

## 特性

- **零配置即用** —— 不需要注册任何平台账号、不需要 token，装上就能跑
- **一行一消息** —— 终端里每输入一行即一条私聊消息，直接触发命令 / 模块处理器
- **回复即打印** —— Bot 通过 SendDSL 回复的内容带 `[Bot]` 前缀打印到 stdout
- **标准动作可用** —— `get_user_info` / `get_self_info` / `get_friend_list` 等返回模拟数据，框架标准动作照常工作
- **多段渲染** —— 非文本消息段（图片 / 语音 / 文件 / @ 等）渲染成可读占位符
- **i18n 跟随** —— 欢迎语 / 退出语跟随框架 `i18n` 语言设置

## 安装

```bash
pip install ErisPulse-TerminalAdapter
```

需要 ErisPulse >= 2.7.1（软依赖——pip 安装本包时不会自动安装框架）。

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

| 字段 | 默认值 | 说明 |
|------|--------|------|
| `bot_id` | `terminal_bot` | Bot 的用户 ID |
| `bot_name` | `TerminalBot` | Bot 昵称 |
| `user_id` | `terminal_user` | 模拟用户的 ID（与 Bot 对话的终端用户）|
| `user_name` | `User` | 模拟用户昵称 |
| `prompt` | `> ` | 输入提示符 |
| `reply_prefix` | `[Bot] ` | Bot 回复的行前缀（留空则不加前缀）|
| `echo_input` | `false` | 是否回显用户输入（管道输入场景下开启）|

适配器注册的平台名为 `terminal`，只有一个私聊会话，没有群组概念。

## 使用

`epsdk run` 启动后，终端就是聊天窗口：

```
> 终端适配器已启动。直接输入消息即可与 Bot 对话，Ctrl+C 或 EOF 退出。
> 输入 /help 查看可用命令。

> /hello
[Bot] Hello, User!
> ping
[Bot] ...
```

也可以通过管道喂入，便于自动化测试：

```bash
echo "/hello" | epsdk run main.py
```

非文本消息段会渲染成占位符（`[image: url]`、`[voice: url]`、`@user_id` 等）。群组相关操作不支持（终端无群组）。

## 说明

- `stdin` 在独立线程中读取，关闭时需等到下一行或 EOF（Ctrl+D / Ctrl+Z）才会退出。
- 欢迎语 / 退出语 / 提示语跟随框架 `i18n` 语言设置。

---

<div align="center">

**相关** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [文档](https://www.erisdev.com) · [问题反馈](https://github.com/ErisPulse/ErisPulse-TerminalAdapter/issues)

</div>