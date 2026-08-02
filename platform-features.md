[English](platform-features.en.md) | [简体中文](platform-features.md) | [繁體中文](platform-features.zh-TW.md) | [日本語](platform-features.ja.md) | [Русский](platform-features.ru.md)

# 终端平台特性文档

TerminalAdapter 把命令行标准输入/输出作为消息通道：终端每一行输入即一条私聊消息，Bot 回复打印到 stdout，用于本地开发调试。

---

## 文档信息

- 对应模块版本: 1.2.6
- 维护者: ErisPulse
- 最后更新: 2026-12-11

## 基本信息

- 平台简介：本地终端（stdin/stdout），无网络通信
- 适配器名称：TerminalAdapter
- 多账户支持：不支持（单账户）
- 会话类型：仅私聊（private）；无群组会话
- 链式修饰支持：支持 `.At()` / `.AtAll()` / `.Reply()` 等链式修饰方法（渲染为文本标记）
- 事件来源：`sys.stdin.readline` 逐行读取；EOF 结束读取循环

## 配置项

| 键 | 类型 | 默认值 | 语义 | 必填 |
|----|------|--------|------|------|
| `bot_id` | string | `terminal_bot` | Bot 用户 ID（事件 `self.user_id`） | 否 |
| `bot_name` | string | `TerminalBot` | Bot 昵称 | 否 |
| `user_id` | string | `terminal_user` | 模拟用户 ID（事件 `user_id`） | 否 |
| `user_name` | string | `User` | 模拟用户昵称 | 否 |
| `prompt` | string | `> ` | 输入提示符 | 否 |
| `reply_prefix` | string | `[Bot] ` | Bot 回复行前缀（留空不加） | 否 |
| `echo_input` | bool | `false` | 回显用户输入（管道输入场景） | 否 |

## 平台扩展字段（事件）

终端输入转换后的消息事件在标准字段之外固定携带：

| 字段 | 类型 | 语义 | 必填条件 |
|------|------|------|----------|
| `terminal_raw` | object | 原始输入，固定为 `{"text": "<输入行>"}` | 消息事件必填 |
| `terminal_raw_type` | string | 原始来源类型，固定为 `stdin_line` | 消息事件必填 |

### 消息事件（`type=message`）

| 字段 | 类型 | 语义 | 必填条件 |
|------|------|------|----------|
| `id` | string | 事件 ID（UUID） | 是 |
| `time` | int | 事件时间戳（秒） | 是 |
| `message_id` | string | 消息 ID（UUID） | 是 |
| `detail_type` | string | 固定 `private` | 是 |
| `platform` / `self.platform` | string | 固定 `terminal` | 是 |
| `self.user_id` / `self.user_name` | string | 配置 `bot_id` / `bot_name` | 是 |
| `user_id` / `user_name` | string | 配置 `user_id` / `user_name` | 是 |
| `message` | array | 单段 `text`（输入行原文） | 是 |
| `alt_message` | string | 输入行原文 | 是 |

### 元事件

`start()` 上报 `connect`，`shutdown()` 上报 `disconnect`（`bot_id` 为配置 `bot_id`）；不产生心跳。

### 不支持行为

- 不产生 `notice` / `request` 事件；无群组、无媒体上传、无消息撤回
- 空输入行忽略；EOF 结束读取循环（不产生事件）

## 发送能力（Send DSL）

`Raw_ob12` 将消息段渲染为文本打印到 stdout；每行输出加 `reply_prefix`。媒体段只输出占位标记，不传输文件内容。

| 段类型 | 渲染结果 | 不支持行为 |
|--------|----------|------------|
| `text` | 原文 | — |
| `image` | `[image: file]` | 不传输图片，仅标记 |
| `audio` | `[voice: file]` | 不播放音频，仅标记 |
| `video` | `[video: file]` | 不传输视频，仅标记 |
| `file` | `[file: file (filename)]`（无文件名时省略括号） | 不传输文件，仅标记 |
| `mention` | `@user_id` | 仅文本标记 |
| `mention_all` | `@all` | 仅文本标记 |
| `reply` | `[reply:message_id]` | 仅文本标记 |
| `node`（合并转发） | 降级为「昵称: 正文」纯文本（多行输出） | 无富文本折叠 |
| 其他段类型 | `[type]` 占位 | 无该段语义 |

字节类字段值（`bytes`/`bytearray`）渲染为 `<binary N bytes>`。

## API 动作

| 动作 | 参数（必填条件） | 语义 | 不支持行为 |
|------|------------------|------|------------|
| `get_status` | 无 | 返回 `enabled`（运行中）与 `boot_time` | — |
| `get_version` | 无 | 返回 `impl` / `version` / `onebot_version`（v12） | — |
| `get_supported_actions` | 无 | 返回支持的动作名列表（下表 9 个支持动作；10002 动作不列入） | — |
| `get_self_info` | 无 | 返回配置 `bot_id` / `bot_name` | — |
| `get_user_info` | `user_id`（可选，缺省为配置模拟用户） | 目标为 Bot 时返回 Bot 昵称，否则返回配置模拟用户 | — |
| `get_friend_list` / `get_user_list` | 无 | 仅返回模拟用户一条 | — |
| `get_group_list` | 无 | 固定空列表 | — |
| `send_message` | 消息参数 | 返回生成的 `message_id`（实际发送走 Send DSL） | — |
| `get_group_info` / `get_group_member_info` / `get_group_member_list` | — | — | 返回 `10002`（终端无群组） |
| `delete_message` | — | — | 返回 `10002`（无法撤回） |
| 其他端点 | — | — | 返回 `10002` |

动作声明口径：`get_supported_actions` 返回 `SUPPORTED_ACTIONS` 常量（9 个支持动作）；
`get_group_info` / `get_group_member_info` / `get_group_member_list` / `delete_message`
显式返回 10002，与兜底 10002 一样不列入声明。全部动作经 `call_api` 本地应答，无网络依赖。
