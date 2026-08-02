[English](platform-features.en.md) | [简体中文](platform-features.md) | [繁體中文](platform-features.zh-TW.md) | [日本語](platform-features.ja.md) | [Русский](platform-features.ru.md)

# 終端平台特性文件

TerminalAdapter 把命令列標準輸入/輸出作為訊息通道：終端每一行輸入即一條私聊訊息，Bot 回覆列印到 stdout，用於本地開發調試。

---

## 文件資訊

- 對應模組版本: 1.2.6
- 維護者: ErisPulse
- 最後更新: 2026-12-11

## 基本資訊

- 平台簡介：本地終端（stdin/stdout），無網路通訊
- 適配器名稱：TerminalAdapter
- 多帳戶支援：不支援（單帳戶）
- 會話類型：僅私聊（private）；無群組會話
- 鏈式修飾支援：支援 `.At()` / `.AtAll()` / `.Reply()` 等鏈式修飾方法（渲染為文字標記）
- 事件來源：`sys.stdin.readline` 逐行讀取；EOF 結束讀取迴圈

## 配置項

| 鍵 | 類型 | 預設值 | 語義 | 必填 |
|----|------|--------|------|------|
| `bot_id` | string | `terminal_bot` | Bot 使用者 ID（事件 `self.user_id`） | 否 |
| `bot_name` | string | `TerminalBot` | Bot 暱稱 | 否 |
| `user_id` | string | `terminal_user` | 模擬使用者 ID（事件 `user_id`） | 否 |
| `user_name` | string | `User` | 模擬使用者暱稱 | 否 |
| `prompt` | string | `> ` | 輸入提示符 | 否 |
| `reply_prefix` | string | `[Bot] ` | Bot 回覆行前綴（留空不加） | 否 |
| `echo_input` | bool | `false` | 回顯使用者輸入（管線輸入場景） | 否 |

## 平台擴展欄位（事件）

終端輸入轉換後的訊息事件在標準欄位之外固定攜帶：

| 欄位 | 類型 | 語義 | 必填條件 |
|------|------|------|----------|
| `terminal_raw` | object | 原始輸入，固定為 `{"text": "<輸入行>"}` | 訊息事件必填 |
| `terminal_raw_type` | string | 原始來源類型，固定為 `stdin_line` | 訊息事件必填 |

### 訊息事件（`type=message`）

| 欄位 | 類型 | 語義 | 必填條件 |
|------|------|------|----------|
| `id` | string | 事件 ID（UUID） | 是 |
| `time` | int | 事件時間戳（秒） | 是 |
| `message_id` | string | 訊息 ID（UUID） | 是 |
| `detail_type` | string | 固定 `private` | 是 |
| `platform` / `self.platform` | string | 固定 `terminal` | 是 |
| `self.user_id` / `self.user_name` | string | 配置 `bot_id` / `bot_name` | 是 |
| `user_id` / `user_name` | string | 配置 `user_id` / `user_name` | 是 |
| `message` | array | 單段 `text`（輸入行原文） | 是 |
| `alt_message` | string | 輸入行原文 | 是 |

### 元事件

`start()` 上報 `connect`，`shutdown()` 上報 `disconnect`（`bot_id` 為配置 `bot_id`）；不產生心跳。

### 不支援行為

- 不產生 `notice` / `request` 事件；無群組、無媒體上傳、無訊息撤回
- 空輸入行忽略；EOF 結束讀取迴圈（不產生事件）

## 發送能力（Send DSL）

`Raw_ob12` 將訊息段渲染為文字列印到 stdout；每行輸出加 `reply_prefix`。媒體段只輸出佔位標記，不傳輸檔案內容。

| 段類型 | 渲染結果 | 不支援行為 |
|--------|----------|------------|
| `text` | 原文 | — |
| `image` | `[image: file]` | 不傳輸圖片，僅標記 |
| `audio` | `[voice: file]` | 不播放音訊，僅標記 |
| `video` | `[video: file]` | 不傳輸視訊，僅標記 |
| `file` | `[file: file (filename)]`（無檔名時省略括號） | 不傳輸檔案，僅標記 |
| `mention` | `@user_id` | 僅文字標記 |
| `mention_all` | `@all` | 僅文字標記 |
| `reply` | `[reply:message_id]` | 僅文字標記 |
| `node`（合併轉發） | 降級為「暱稱: 正文」純文字（多行輸出） | 無富文字摺疊 |
| 其他段類型 | `[type]` 佔位 | 無該段語義 |

位元組類欄位值（`bytes`/`bytearray`）渲染為 `<binary N bytes>`。

## API 動作

| 動作 | 參數（必填條件） | 語義 | 不支援行為 |
|------|------------------|------|------------|
| `get_status` | 無 | 返回 `enabled`（執行中）與 `boot_time` | — |
| `get_version` | 無 | 返回 `impl` / `version` / `onebot_version`（v12） | — |
| `get_supported_actions` | 無 | 返回支援的動作名清單（下表 9 個支援動作；10002 動作不列入） | — |
| `get_self_info` | 無 | 返回配置 `bot_id` / `bot_name` | — |
| `get_user_info` | `user_id`（可選，預設為配置模擬使用者） | 目標為 Bot 時返回 Bot 暱稱，否則返回配置模擬使用者 | — |
| `get_friend_list` / `get_user_list` | 無 | 僅返回模擬使用者一條 | — |
| `get_group_list` | 無 | 固定空清單 | — |
| `send_message` | 訊息參數 | 返回產生的 `message_id`（實際發送走 Send DSL） | — |
| `get_group_info` / `get_group_member_info` / `get_group_member_list` | — | — | 返回 `10002`（終端無群組） |
| `delete_message` | — | — | 返回 `10002`（無法撤回） |
| 其他端點 | — | — | 返回 `10002` |

動作聲明口徑：`get_supported_actions` 返回 `SUPPORTED_ACTIONS` 常數（9 個支援動作）；
`get_group_info` / `get_group_member_info` / `get_group_member_list` / `delete_message`
顯式返回 10002，與兜底 10002 一樣不列入聲明。全部動作經 `call_api` 本地應答，無網路依賴。