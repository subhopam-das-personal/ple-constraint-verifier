#!/usr/bin/env python3
"""Self-check for serve.py's time cap and context budget (no model, no server)."""

import asyncio
import os
import pathlib
import sys
import time

os.environ.setdefault("MODEL_NAME", "test")
os.environ.setdefault("OPENAI_API_KEY", "test")
os.environ["CONTEXT_CHARS"] = "500"
os.environ["HARNESS_MAX_SEC"] = "5"
os.environ["MAX_TURNS"] = "2"
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

import serve  # noqa: E402


class FakeSession:
    def __init__(self, left=100):
        self.left = left
        self.logs = []

    def time_left(self):
        return self.left

    async def log(self, msg):
        self.logs.append(msg)


async def main():
    assert serve.CONTEXT_CHARS == 500
    assert serve.HARNESS_MAX_SEC == 5
    assert serve.MAX_TURNS == 2

    s = FakeSession()
    assert serve.left_seconds(s) == 100
    s._cap_deadline = time.monotonic() + 2
    assert 0 < serve.left_seconds(s) <= 2
    s.left = 0.5
    assert serve.left_seconds(s) == 0.5

    msgs = [
        {"role": "tool", "content": "x" * 3000},
        {"role": "assistant", "content": None, "tool_calls": [
            {"id": "1", "type": "function",
             "function": {"name": "write_file", "arguments": "y" * 2500}}]},
    ]
    assert serve.context_chars(msgs) == 5500
    await serve.trim_context(s, msgs)
    assert serve.context_chars(msgs) < 5500
    assert len(msgs[0]["content"]) <= serve.CUT_KEEP + 100
    assert len(msgs[1]["tool_calls"][0]["function"]["arguments"]) < 100
    assert not await serve.shorten(s, msgs)

    print("caps test: PASS")


if __name__ == "__main__":
    asyncio.run(main())
