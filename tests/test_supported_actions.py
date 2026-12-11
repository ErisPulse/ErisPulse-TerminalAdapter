"""动作声明契约：声明 9 个支持动作；4 个显式 10002 动作不入声明；pf 文档同口径。"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from TerminalAdapter.Core import SUPPORTED_ACTIONS, TerminalAdapter

EXPECTED_SUPPORTED = {
    "get_status",
    "get_version",
    "get_supported_actions",
    "get_self_info",
    "get_user_info",
    "get_friend_list",
    "get_user_list",
    "get_group_list",
    "send_message",
}

EXPLICIT_UNSUPPORTED = {
    "get_group_info",
    "get_group_member_info",
    "get_group_member_list",
    "delete_message",
}

DOC = Path(__file__).resolve().parent.parent / "platform-features.md"


def test_declaration_matches_supported_set():
    assert set(SUPPORTED_ACTIONS) == EXPECTED_SUPPORTED
    assert len(SUPPORTED_ACTIONS) == len(EXPECTED_SUPPORTED)


def test_declared_actions_answer_ok():
    adapter = TerminalAdapter()
    for action in SUPPORTED_ACTIONS:
        result = asyncio.run(adapter.call_api(action))
        assert result["status"] == "ok", action


def test_explicit_unsupported_return_10002_and_not_declared():
    adapter = TerminalAdapter()
    declared = asyncio.run(adapter.call_api("get_supported_actions"))["data"]
    for action in EXPLICIT_UNSUPPORTED:
        result = asyncio.run(adapter.call_api(action))
        assert result["retcode"] == 10002, action
        assert action not in declared


def test_pf_declaration_wording_aligned():
    """pf 不得声称声明返回文档所列全部动作（含 10002 动作）。"""
    text = DOC.read_text(encoding="utf-8")
    assert "10002 动作不列入" in text
    assert "返回本文档所列动作名列表" not in text