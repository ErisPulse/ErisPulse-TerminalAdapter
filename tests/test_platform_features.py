"""platform-features.md 与实现同步（离线）。

文档缺失或平台扩展字段未落文档时失败；不读取用户 config、不发起网络请求。
"""

from pathlib import Path

from TerminalAdapter import __version__
from TerminalAdapter.Core import TerminalAdapter

DOC = Path(__file__).resolve().parent.parent / "platform-features.md"


def test_platform_features_doc_exists():
    assert DOC.is_file(), "缺少 platform-features.md"


def test_platform_features_records_version():
    text = DOC.read_text(encoding="utf-8")
    assert f"对应模块版本: {__version__}" in text


def test_stdin_event_extension_fields_are_documented():
    text = DOC.read_text(encoding="utf-8")
    assert "terminal_raw" in text
    assert "terminal_raw_type" in text
    assert "stdin_line" in text
    assert TerminalAdapter._render_segments(
        [{"type": "text", "data": {"text": "hi"}}]
    ) == "hi"
