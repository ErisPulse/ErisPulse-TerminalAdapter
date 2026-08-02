[English](platform-features.en.md) | [简体中文](platform-features.md) | [繁體中文](platform-features.zh-TW.md) | [日本語](platform-features.ja.md) | [Русский](platform-features.ru.md)

# ターミナルプラットフォーム機能ドキュメント

TerminalAdapter はコマンドラインの標準入出力をメッセージチャネルとして使う：端末の各行の入力が 1 件のプライベートメッセージとなり、Bot の返信は stdout に出力される。ローカル開発・デバッグ用。

---

## ドキュメント情報

- 対応モジュールバージョン: 1.2.6
- メンテナー: ErisPulse
- 最終更新: 2026-12-11

## 基本情報

- プラットフォーム概要：ローカル端末（stdin/stdout）、ネットワーク通信なし
- アダプター名：TerminalAdapter
- マルチアカウント：非対応（単一アカウント）
- セッションタイプ：プライベート（private）のみ；グループセッションなし
- チェーン修飾：`.At()` / `.AtAll()` / `.Reply()` などのチェーン修飾メソッドに対応（テキストマーカーとしてレンダリング）
- イベントソース：`sys.stdin.readline` で 1 行ずつ読み取り；EOF で読み取りループ終了

## 設定項目

| キー | 型 | デフォルト | 意味 | 必須 |
|----|------|--------|------|------|
| `bot_id` | string | `terminal_bot` | Bot ユーザー ID（イベント `self.user_id`） | いいえ |
| `bot_name` | string | `TerminalBot` | Bot ニックネーム | いいえ |
| `user_id` | string | `terminal_user` | モックユーザー ID（イベント `user_id`） | いいえ |
| `user_name` | string | `User` | モックユーザーニックネーム | いいえ |
| `prompt` | string | `> ` | 入力プロンプト | いいえ |
| `reply_prefix` | string | `[Bot] ` | Bot 返信行のプレフィックス（空なら付与しない） | いいえ |
| `echo_input` | bool | `false` | ユーザー入力のエコー（パイプ入力シナリオ） | いいえ |

## プラットフォーム拡張フィールド（イベント）

端末入力から変換されたメッセージイベントは、標準フィールドに加えて常に以下を伴う：

| フィールド | 型 | 意味 | 必須条件 |
|------|------|------|----------|
| `terminal_raw` | object | 元の入力、固定で `{"text": "<入力行>"}` | メッセージイベントで必須 |
| `terminal_raw_type` | string | 元のソースタイプ、固定で `stdin_line` | メッセージイベントで必須 |

### メッセージイベント（`type=message`）

| フィールド | 型 | 意味 | 必須条件 |
|------|------|------|----------|
| `id` | string | イベント ID（UUID） | はい |
| `time` | int | イベントタイムスタンプ（秒） | はい |
| `message_id` | string | メッセージ ID（UUID） | はい |
| `detail_type` | string | 固定 `private` | はい |
| `platform` / `self.platform` | string | 固定 `terminal` | はい |
| `self.user_id` / `self.user_name` | string | 設定 `bot_id` / `bot_name` | はい |
| `user_id` / `user_name` | string | 設定 `user_id` / `user_name` | はい |
| `message` | array | 単一 `text` セグメント（入力行の原文） | はい |
| `alt_message` | string | 入力行の原文 | はい |

### メタイベント

`start()` は `connect` を、`shutdown()` は `disconnect` を報告（`bot_id` は設定の `bot_id`）；ハートビートは生成しない。

### 非対応の動作

- `notice` / `request` イベントは生成しない；グループなし、メディアアップロードなし、メッセージ撤回なし
- 空の入力行は無視；EOF で読み取りループ終了（イベントは生成しない）

## 送信能力（Send DSL）

`Raw_ob12` はメッセージセグメントをテキストとしてレンダリングし stdout に出力する；各行の出力に `reply_prefix` を付与。メディアセグメントはプレースホルダーマーカーのみ出力し、ファイル内容は転送しない。

| セグメントタイプ | レンダリング結果 | 非対応の動作 |
|--------|----------|------------|
| `text` | 原文 | — |
| `image` | `[image: file]` | 画像は転送せず、マーカーのみ |
| `audio` | `[voice: file]` | 音声は再生せず、マーカーのみ |
| `video` | `[video: file]` | 動画は転送せず、マーカーのみ |
| `file` | `[file: file (filename)]`（ファイル名がない場合は括弧を省略） | ファイルは転送せず、マーカーのみ |
| `mention` | `@user_id` | テキストマーカーのみ |
| `mention_all` | `@all` | テキストマーカーのみ |
| `reply` | `[reply:message_id]` | テキストマーカーのみ |
| `node`（まとめ転送） | 「ニックネーム: 本文」のプレーンテキストに降格（複数行出力） | リッチテキストの折りたたみなし |
| その他のセグメントタイプ | `[type]` プレースホルダー | そのセグメントの意味なし |

バイト型フィールド値（`bytes`/`bytearray`）は `<binary N bytes>` としてレンダリングされる。

## API アクション

| アクション | パラメーター（必須条件） | 意味 | 非対応の動作 |
|------|------------------|------|------------|
| `get_status` | なし | `enabled`（実行中）と `boot_time` を返す | — |
| `get_version` | なし | `impl` / `version` / `onebot_version`（v12）を返す | — |
| `get_supported_actions` | なし | 対応アクション名のリストを返す（下表の 9 件の対応アクション；10002 アクションは含めない） | — |
| `get_self_info` | なし | 設定の `bot_id` / `bot_name` を返す | — |
| `get_user_info` | `user_id`（任意、省略時は設定のモックユーザー） | 対象が Bot なら Bot ニックネームを、それ以外は設定のモックユーザーを返す | — |
| `get_friend_list` / `get_user_list` | なし | モックユーザー 1 件のみ返す | — |
| `get_group_list` | なし | 固定の空リスト | — |
| `send_message` | メッセージパラメーター | 生成された `message_id` を返す（実際の送信は Send DSL 経由） | — |
| `get_group_info` / `get_group_member_info` / `get_group_member_list` | — | — | `10002` を返す（端末にグループなし） |
| `delete_message` | — | — | `10002` を返す（撤回不可） |
| その他のエンドポイント | — | — | `10002` を返す |

アクション宣言の基準：`get_supported_actions` は `SUPPORTED_ACTIONS` 定数（9 件の対応アクション）を返す；
`get_group_info` / `get_group_member_info` / `get_group_member_list` / `delete_message` は
明示的に 10002 を返し、フォールバックの 10002 と同様に宣言に含めない。全アクションは `call_api` でローカル応答し、ネットワーク依存はない。