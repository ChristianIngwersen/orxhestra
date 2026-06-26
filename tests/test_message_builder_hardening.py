from types import SimpleNamespace

import pytest
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

from orxhestra.agents.message_builder import MessageBuilder
from orxhestra.events.event import Event, EventType
from orxhestra.models.part import Content, ToolCallPart, ToolResponsePart


def _user(text: str) -> Event:
    return Event(
        type=EventType.USER_MESSAGE,
        author="user",
        content=Content.from_text(text),
    )


def _agent_text(text: str) -> Event:
    return Event(
        type=EventType.AGENT_MESSAGE,
        author="agent",
        content=Content.from_text(text),
    )


def _tool_call(call_id: str, name: str = "some_tool") -> Event:
    return Event(
        type=EventType.AGENT_MESSAGE,
        author="agent",
        content=Content(parts=[ToolCallPart(tool_call_id=call_id, tool_name=name)]),
    )


def _tool_response(call_id: str, name: str = "some_tool") -> Event:
    return Event(
        type=EventType.TOOL_RESPONSE,
        author="agent",
        content=Content(
            parts=[ToolResponsePart(tool_call_id=call_id, tool_name=name, result="ok")]
        ),
    )


def test_interleaved_user_message_moves_after_tool_result() -> None:
    builder = MessageBuilder()
    events = [
        _user("first message"),
        _tool_call("A"),
        _user("second message sent while the tool was running"),
        _tool_response("A"),
    ]

    messages = builder.events_to_messages(events)

    assert [type(message) for message in messages] == [
        HumanMessage,
        AIMessage,
        ToolMessage,
        HumanMessage,
    ]
    assert messages[1].tool_calls[0]["id"] == "A"
    assert messages[2].tool_call_id == "A"


def test_orphan_tool_response_dropped() -> None:
    builder = MessageBuilder()
    events = [_user("hello"), _tool_response("GHOST"), _agent_text("answer")]

    messages = builder.events_to_messages(events)

    assert not any(isinstance(message, ToolMessage) for message in messages)


def test_parallel_calls_keep_results_adjacent() -> None:
    builder = MessageBuilder()
    events = [
        _user("hello"),
        Event(
            type=EventType.AGENT_MESSAGE,
            author="agent",
            content=Content(
                parts=[
                    ToolCallPart(tool_call_id="A", tool_name="t1"),
                    ToolCallPart(tool_call_id="B", tool_name="t2"),
                ]
            ),
        ),
        _tool_response("A", "t1"),
        _user("interleaved"),
        _tool_response("B", "t2"),
    ]

    messages = builder.events_to_messages(events)

    assert [type(message) for message in messages] == [
        HumanMessage,
        AIMessage,
        ToolMessage,
        ToolMessage,
        HumanMessage,
    ]
    assert {messages[2].tool_call_id, messages[3].tool_call_id} == {"A", "B"}


@pytest.mark.asyncio
async def test_format_hostile_prompt_falls_back_to_raw() -> None:
    prompt = 'Return `{accounts: [{account, points: [{x: "YYYY-MM", y: value}]}]}`.'
    builder = MessageBuilder(instructions=prompt)
    ctx = SimpleNamespace(state={"active_agent": "analyst"})

    assert await builder.resolve_instructions(ctx) == prompt


@pytest.mark.asyncio
async def test_wellformed_prompt_still_substitutes_state() -> None:
    builder = MessageBuilder(instructions="Active client: {client_name}.")
    ctx = SimpleNamespace(state={"client_name": "Bin2Bil"})

    assert await builder.resolve_instructions(ctx) == "Active client: Bin2Bil."
