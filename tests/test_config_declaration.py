"""配置声明形态契约（离线）：基类归属、默认值与键集合。

不读取用户 config、不发起网络请求；仅断言类声明与 dataclass 默认值。
"""

from dataclasses import fields, is_dataclass

from ErisPulse.Core.Bases import BaseConfig

from TerminalAdapter.Core import TerminalAdapter

# 已发布全局配置键，不得改名
CONFIG_KEYS = {
    "bot_id",
    "bot_name",
    "user_id",
    "user_name",
    "prompt",
    "reply_prefix",
    "echo_input",
}


def test_config_is_baseconfig_subclass():
    cls = TerminalAdapter.ConfigClass
    assert cls is not None
    assert is_dataclass(cls)
    assert issubclass(cls, BaseConfig)


def test_config_defaults_unchanged():
    cfg = TerminalAdapter.ConfigClass()
    assert cfg.bot_id == "terminal_bot"
    assert cfg.bot_name == "TerminalBot"
    assert cfg.user_id == "terminal_user"
    assert cfg.user_name == "User"
    assert cfg.prompt == "> "
    assert cfg.reply_prefix == "[Bot] "
    assert cfg.echo_input is False


def test_config_key_set_unchanged():
    names = {f.name for f in fields(TerminalAdapter.ConfigClass)}
    assert names == CONFIG_KEYS
    assert not any(n.startswith("_") for n in names)
