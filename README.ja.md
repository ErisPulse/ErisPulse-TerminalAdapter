[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-TerminalAdapter" />

# ErisPulse-TerminalAdapter

**ErisPulse ターミナルアダプター — 端末がそのままチャット、設定不要**

<p>
  <a href="https://github.com/ErisPulse/ErisPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/adapter.svg" alt="ErisPulse">
</p>

</div>

---

## 特徴

- **設定不要** —— プラットフォームのアカウントや token は不要。インストールしてすぐ実行できる
- **1 行 = 1 メッセージ** —— 端末に入力した各行がプライベートメッセージとなり、コマンド / モジュールハンドラーを直接トリガーする
- **返信は stdout に出力** —— Bot の SendDSL による返信は `[Bot]` プレフィックス付きで stdout に出力される
- **標準アクションが利用可能** —— `get_user_info` / `get_self_info` / `get_friend_list` などはモックデータを返し、フレームワークの標準アクションがそのまま動作する
- **可読なレンダリング** —— 非テキストセグメント（画像 / 音声 / ファイル / メンションなど）は可読なプレースホルダーとしてレンダリングされる
- **i18n 追従** —— 開始 / 終了 / ヒントのメッセージはフレームワークの `i18n` 言語設定に従う

## インストール

```bash
pip install ErisPulse-TerminalAdapter
```

ErisPulse >= 2.7.1 が必要（ソフト依存 —— pip で本パッケージをインストールしてもフレームワークは自動インストールされない）。

## 設定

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

| フィールド | デフォルト | 説明 |
|------|--------|------|
| `bot_id` | `terminal_bot` | Bot のユーザー ID |
| `bot_name` | `TerminalBot` | Bot のニックネーム |
| `user_id` | `terminal_user` | モックユーザーの ID（Bot と対話する端末ユーザー）|
| `user_name` | `User` | モックユーザーのニックネーム |
| `prompt` | `> ` | 入力プロンプト |
| `reply_prefix` | `[Bot] ` | Bot 返信行のプレフィックス（空なら付与しない）|
| `echo_input` | `false` | ユーザー入力をエコーするか（パイプ入力時に有効）|

アダプターはプラットフォーム名 `terminal` で登録され、プライベートチャットセッションが 1 つだけ存在する（グループの概念はない）。

## 使い方

`epsdk run` で起動すると、端末がそのままチャットウィンドウになる：

```
> 终端适配器已启动。直接输入消息即可与 Bot 对话，Ctrl+C 或 EOF 退出。
> 输入 /help 查看可用命令。

> /hello
[Bot] Hello, User!
> ping
[Bot] ...
```

パイプで入力することもでき、自動化テストに便利：

```bash
echo "/hello" | epsdk run main.py
```

非テキストセグメントはプレースホルダー（`[image: url]`、`[voice: url]`、`@user_id` など）としてレンダリングされる。グループ関連の操作は非対応（端末にグループはない）。

## 補足

- `stdin` は独立したスレッドで読み取るため、終了時は次の行または EOF（Ctrl+D / Ctrl+Z）までリーダーが戻らない。
- 開始 / 終了 / ヒントのメッセージはフレームワークの `i18n` 言語設定に従う。

---

<div align="center">

**関連** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [ドキュメント](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-TerminalAdapter/issues)

</div>