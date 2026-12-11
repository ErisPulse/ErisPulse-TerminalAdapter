"""异常路径：stdin 断读/EOF/关闭收尾/stdout 失效的留痕与软降级（离线桩）。"""

import asyncio
import logging
import sys
from pathlib import Path
from unittest.mock import AsyncMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from TerminalAdapter.Core import TerminalAdapter


class _BrokenStdin:
    """首次 readline 抛 OSError，其后返回 EOF。"""

    def __init__(self):
        self.calls = 0

    def readline(self):
        self.calls += 1
        if self.calls == 1:
            raise OSError("stub stdin reset")
        return ""


@pytest.mark.asyncio
async def test_stdin_read_failure_warns_and_retries(monkeypatch, caplog):
    """断线：stdin 读取异常 warning 留痕并按类常量退避，随后 EOF 正常退出。"""
    ad = TerminalAdapter()
    ad.logger = logging.getLogger("terminal.test.stdin")
    ad._running = True
    monkeypatch.setattr(sys, "stdin", _BrokenStdin())
    sleeps = []

    async def fake_sleep(seconds):
        sleeps.append(seconds)

    monkeypatch.setattr(asyncio, "sleep", fake_sleep)
    with caplog.at_level(logging.DEBUG):
        await asyncio.wait_for(ad._read_loop(), timeout=2)
    assert sleeps == [TerminalAdapter.STDIN_RETRY_DELAY]
    assert any(
        r.levelno == logging.WARNING and "读取 stdin 失败" in r.message
        for r in caplog.records
    )


@pytest.mark.asyncio
async def test_stdin_eof_exits_cleanly(monkeypatch, caplog):
    """断线：EOF（空串）直接退出读取循环，不产生错误日志。"""
    ad = TerminalAdapter()
    ad.logger = logging.getLogger("terminal.test.eof")
    ad._running = True

    class _EofStdin:
        def readline(self):
            return ""

    monkeypatch.setattr(sys, "stdin", _EofStdin())
    with caplog.at_level(logging.DEBUG):
        await asyncio.wait_for(ad._read_loop(), timeout=2)
    assert not any(r.levelno >= logging.WARNING for r in caplog.records)


@pytest.mark.asyncio
async def test_shutdown_teardown_exception_logs_debug(monkeypatch, caplog):
    """清理路径：读取任务收尾抛异常时 debug 留痕，shutdown 不抛出。"""
    ad = TerminalAdapter()
    ad.logger = logging.getLogger("terminal.test.shutdown")
    ad.emit_meta = AsyncMock()

    async def bad_task():
        try:
            await asyncio.sleep(3600)
        except asyncio.CancelledError:
            raise RuntimeError("stub teardown broken")

    ad._read_task = asyncio.create_task(bad_task())
    await asyncio.sleep(0)
    with caplog.at_level(logging.DEBUG):
        await asyncio.wait_for(ad.shutdown(), timeout=2)
    assert any("收尾异常" in r.message for r in caplog.records)
    ad.emit_meta.assert_awaited()


def test_write_raw_broken_stdout_logs_debug(monkeypatch, caplog):
    """坏响应：stdout 不可写时 debug 留痕并丢弃输出，不抛出。"""

    class _BrokenStdout:
        def write(self, s):
            raise OSError("stdout closed")

        def flush(self):
            pass

    monkeypatch.setattr(sys, "stdout", _BrokenStdout())
    with caplog.at_level(logging.DEBUG):
        TerminalAdapter._write_raw("secret-output-content")
    assert any("stdout 写入失败" in r.message for r in caplog.records)
    assert all("secret-output-content" not in r.getMessage() for r in caplog.records)


@pytest.mark.asyncio
async def test_emit_failure_warns_and_continues(monkeypatch, caplog):
    """坏响应：事件分发异常 warning 留痕后退避，下一行 EOF 正常退出。"""
    ad = TerminalAdapter()
    ad.logger = logging.getLogger("terminal.test.emit")
    ad._running = True

    class _OneLineStdin:
        def __init__(self):
            self.calls = 0

        def readline(self):
            self.calls += 1
            return "hello\n" if self.calls == 1 else ""

    monkeypatch.setattr(sys, "stdin", _OneLineStdin())

    async def broken_emit(event):
        raise ConnectionError("stub emit broken")

    from ErisPulse.Core.adapter import adapter as adapter_mgr

    monkeypatch.setattr(adapter_mgr, "emit", broken_emit)

    async def fake_sleep(seconds):
        pass

    monkeypatch.setattr(asyncio, "sleep", fake_sleep)
    with caplog.at_level(logging.DEBUG):
        await asyncio.wait_for(ad._read_loop(), timeout=2)
    assert any(
        r.levelno == logging.WARNING and "读取 stdin 失败" in r.message
        for r in caplog.records
    )