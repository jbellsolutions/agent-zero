"""
Minimal multi-turn agent loop (educational template).

No external API keys required: uses a tiny FakeModel for demonstration.
Replace FakeModel with your L1 transport (Anthropic, OpenAI, local, etc.).

Run: python templates/claude-code-style-harness/python/minimal_turn_loop.py
"""

from __future__ import annotations

import asyncio
import json
from dataclasses import dataclass, field
from typing import Any, Awaitable, Callable, Protocol


# --- Message shapes (align with 02-agent-loop-spec.md) ---


@dataclass
class ToolCall:
    id: str
    name: str
    input: dict[str, Any]


@dataclass
class AssistantTurn:
    text: str
    tool_calls: list[ToolCall] = field(default_factory=list)


@dataclass
class ToolResultMsg:
    tool_use_id: str
    content: str
    is_error: bool = False


HistoryItem = dict[str, Any]


# --- Tool execution ---

ToolFn = Callable[[dict[str, Any]], Awaitable[str]]


async def echo_tool(args: dict[str, Any]) -> str:
    return json.dumps({"echo": args.get("text", "")})


# --- Permissions: return True to allow ---

PermissionFn = Callable[[str, dict[str, Any]], Awaitable[bool]]


async def allow_all(_name: str, _args: dict[str, Any]) -> bool:
    return True


# --- Model transport protocol (implement for real backends) ---


class ModelClient(Protocol):
    async def complete(
        self, system: str, history: list[HistoryItem], tool_defs: list[dict[str, Any]]
    ) -> AssistantTurn: ...


@dataclass
class FakeModel:
    """Drives a fixed sequence: one tool call, then final text."""

    planned: list[AssistantTurn]

    async def complete(
        self, system: str, history: list[HistoryItem], tool_defs: list[dict[str, Any]]
    ) -> AssistantTurn:
        if not self.planned:
            return AssistantTurn(text="(no more scripted turns)")
        return self.planned.pop(0)


# --- Orchestrator ---


@dataclass
class HarnessConfig:
    system_prompt: str
    tools: dict[str, ToolFn]
    tool_definitions: list[dict[str, Any]]
    max_turns: int = 8
    permission: PermissionFn = allow_all


async def run_turn_loop(
    user_message: str,
    model: ModelClient,
    config: HarnessConfig,
) -> list[HistoryItem]:
    history: list[HistoryItem] = [{"role": "user", "content": user_message}]

    for _ in range(config.max_turns):
        turn = await model.complete(config.system_prompt, history, config.tool_definitions)

        if turn.tool_calls:
            # Record assistant message with tool_use blocks (simplified single dict)
            history.append(
                {
                    "role": "assistant",
                    "content": turn.text or None,
                    "tool_calls": [
                        {"id": tc.id, "name": tc.name, "input": tc.input}
                        for tc in turn.tool_calls
                    ],
                }
            )
            for tc in turn.tool_calls:
                if not await config.permission(tc.name, tc.input):
                    history.append(
                        {
                            "role": "tool_result",
                            "tool_use_id": tc.id,
                            "content": "Permission denied",
                            "is_error": True,
                        }
                    )
                    continue
                fn = config.tools.get(tc.name)
                if not fn:
                    history.append(
                        {
                            "role": "tool_result",
                            "tool_use_id": tc.id,
                            "content": f"Unknown tool: {tc.name}",
                            "is_error": True,
                        }
                    )
                    continue
                try:
                    out = await fn(tc.input)
                except Exception as e:  # noqa: BLE001 — template: classify in production
                    history.append(
                        {
                            "role": "tool_result",
                            "tool_use_id": tc.id,
                            "content": str(e),
                            "is_error": True,
                        }
                    )
                else:
                    history.append(
                        {
                            "role": "tool_result",
                            "tool_use_id": tc.id,
                            "content": out,
                            "is_error": False,
                        }
                    )
            continue

        history.append({"role": "assistant", "content": turn.text})
        break

    return history


async def _demo() -> None:
    tool_defs = [
        {
            "name": "echo",
            "description": "Returns the given text as JSON.",
            "input_schema": {
                "type": "object",
                "properties": {"text": {"type": "string"}},
                "required": ["text"],
            },
        }
    ]
    cfg = HarnessConfig(
        system_prompt="You are a demo agent. Use echo once if asked.",
        tools={"echo": echo_tool},
        tool_definitions=tool_defs,
    )
    model = FakeModel(
        planned=[
            AssistantTurn(
                text="",
                tool_calls=[ToolCall(id="call_1", name="echo", input={"text": "hello"})],
            ),
            AssistantTurn(text="Done."),
        ]
    )
    hist = await run_turn_loop("Please echo hello.", model, cfg)
    print(json.dumps(hist, indent=2))


if __name__ == "__main__":
    asyncio.run(_demo())
