<p align="center">
  <img src="https://raw.githubusercontent.com/ChristianIngwersen/orxhestra/main/assets/logo_text_bottom.svg" width="400" alt="orxhestra logo">
</p>

<p align="center">
  <strong>Komma-maintained public fork of Orxhestra.</strong>
</p>

<p align="center">
  <a href="https://pypi.org/project/komma-orxhestra/"><img src="https://img.shields.io/pypi/v/komma-orxhestra" alt="PyPI"></a>
  <a href="https://pypi.org/project/komma-orxhestra/"><img src="https://img.shields.io/pypi/pyversions/komma-orxhestra" alt="Python"></a>
  <a href="https://github.com/ChristianIngwersen/orxhestra/blob/main/LICENSE"><img src="https://img.shields.io/github/license/ChristianIngwersen/orxhestra" alt="License"></a>
</p>

<br>

## About this fork

This repository is a public Komma-maintained fork of [NicolaiLassen/orxhestra](https://github.com/NicolaiLassen/orxhestra), originally authored by Nicolai M. T. Lassen. It is not the official Orxhestra repository and is not maintained by, endorsed by, or affiliated with the upstream maintainer unless upstream states that explicitly.

This fork exists to stage compatibility and production-hardening patches before they are either merged upstream or carried here as fork-specific behavior.

### What changed and why

The current `0.0.16.post1` release changes package identity and documentation only:

- Distribution name: `komma-orxhestra`.
- Import package: still `orxhestra`, so application imports remain source-compatible.
- Package metadata and README badges now point at the public fork.
- Fork notice and changelog make the relationship to upstream explicit.

This release is intentionally narrow. Runtime behavior is unchanged from upstream `orxhestra` `v0.0.16`, which lets applications switch package source before upgrading Orxhestra runtime behavior.

### Compatibility

`komma-orxhestra` installs the `orxhestra` import package and cannot be installed beside upstream `orxhestra` in the same Python environment.

Install commands using `pip install orxhestra` refer to the upstream PyPI package. Install this fork with:

```bash
pip install komma-orxhestra
```

### Attribution and license

Orxhestra is licensed under Apache-2.0. This fork keeps the upstream license and copyright notices intact. See [LICENSE](LICENSE).

Original project copyright: Copyright 2025 Nicolai M. T. Lassen.

No upstream `NOTICE` file was present when this section was added. If upstream adds one later, this fork should retain and distribute it as required by Apache-2.0.

### Fork changelog

- `0.0.16.post1`: rename the distribution to `komma-orxhestra`, update package metadata, and add this public fork notice. No runtime behavior changes relative to upstream `v0.0.16`.

## Upstream Orxhestra README

The rest of this document is the upstream README with install commands adjusted where they refer to this fork.

Compose multi-agent AI systems with async event streaming, agent hierarchies, and built-in support for MCP and A2A protocols.

## Orx CLI

Turn any `orx.yaml` agent setup into an interactive terminal agent. Ships with a coding agent out of the box — or compose your own.

```bash
pip install komma-orxhestra[cli,openai]
orx
```

```
+-- orx - terminal coding agent ------------------------------------+
|  model: gpt-5.4   workspace: ~/my-project   /help for commands    |
+-------------------------------------------------------------------+

orx> add error handling to the API routes

  > read_file(src/api/routes.py)
  > grep(pattern="raise", path=src/api/)
  > write_todos(3 tasks)

  Tasks
  * Add try/except to all route handlers  [in progress]
  - Add custom error response model
  - Write tests for error cases

  > edit_file(src/api/routes.py)
  > shell_exec(pytest tests/test_api.py)
  4 passed

  Done - added structured error handling to all 4 route handlers
  with a custom ErrorResponse model. All tests pass.
```

### Features

- **Any LLM** — OpenAI, Anthropic, Google via `--model gpt-5.4` / `claude-sonnet-4-6` / `gemini-2.0-flash`
- **Streaming** — real-time token rendering with Markdown formatting
- **Tool approval** — prompts before destructive operations (write, edit, shell)
- **Task planning** — structured todo lists visible in the terminal
- **Sub-agent delegation** — spawn isolated agents for complex subtasks
- **AGENTS.md memory** — persistent project context across sessions
- **Local context injection** — auto-detects language, git state, package manager, project tree
- **Context summarization** — auto-compacts long conversations, `/compact` command
- **Orx YAML** — run any orx.yaml agent team: `orx my-agents.yaml`

### Usage

```bash
orx                               # interactive REPL (default model)
orx --model claude-sonnet-4-6     # use a specific model
orx -c "fix the failing tests"    # single-shot command
orx my-agents.yaml                # run a custom orx file
orx --auto-approve                # skip approval prompts
orx orx.yaml --serve -p 9000      # start as A2A server
```

### Commands

| Command | Description |
|---------|-------------|
| `/model <name>` | Switch model mid-session |
| `/clear` | Reset conversation |
| `/compact` | Summarize old messages to free context |
| `/todos` | Show current task list |
| `/help` | Show all commands |
| `/exit` | Exit |

---

## Quickstart (SDK)

```bash
pip install komma-orxhestra
# or
uv add komma-orxhestra
```

```python
from orxhestra import LlmAgent, Runner, InMemorySessionService

agent = LlmAgent(
    name="assistant",
    model="gpt-5.4",
    instructions="You are a helpful assistant.",
)

runner = Runner(agent=agent, session_service=InMemorySessionService())
response = await runner.run(user_id="user1", session_id="s1", new_message="Hello!")

for event in response:
    print(event.content)
```

> [!TIP]
> For upstream documentation, guides, and API reference, visit [docs.orxhestra.com](https://docs.orxhestra.com).

## Features

- **Agent ensemble** - LLM, ReAct, Sequential, Parallel, and Loop agents
- **Event streaming** - Async event-driven architecture with real-time streaming
- **Composer** - Conduct entire agent orchestras declaratively with YAML
- **Tools** - Function tools, filesystem tools, agent-as-tool, shell, and long-running tool support
- **Planners** - Choreograph task execution with PlanReAct and TaskPlanner strategies
- **Skills** - Reusable, composable agent repertoires
- **MCP** - Model Context Protocol integration for tool servers
- **A2A** - Agent-to-Agent protocol for cross-service harmonization
- **Memory** - Pluggable memory stores for persistent agent context
- **Tracing** - Built-in support for Langfuse, LangSmith, and custom callbacks

## Agents at a glance

| Agent | Description |
|-------|-------------|
| `LlmAgent` | Chat model agent with tools, instructions, and structured output |
| `ReActAgent` | Reasoning + acting loop with automatic tool use |
| `SequentialAgent` | Runs sub-agents in order |
| `ParallelAgent` | Runs sub-agents concurrently |
| `LoopAgent` | Repeats a sub-agent until exit condition |
| `A2AAgent` | Connects to remote agents via A2A protocol |

## Composer

Define entire agent orchestras in a single YAML file — no Python wiring needed. Compose LLM agents, loops, pipelines, tools, and review cycles declaratively. The example below builds a coding agent that plans, implements with filesystem + shell access, and self-reviews in a loop:

```yaml
defaults:
  model:
    provider: openai
    name: gpt-5.4

tools:
  exit:
    builtin: "exit_loop"
  filesystem:
    builtin: "filesystem"
  shell:
    builtin: "shell"

agents:
  planner:
    type: llm
    description: "Plans the implementation steps for the coder agent."
    instructions: |
      Output a numbered list of concrete steps the coder
      should execute. Each step must be an actionable file
      operation or shell command.

  coder:
    type: llm
    description: "Implements code changes with filesystem and shell access."
    instructions: |
      Follow the plan from the previous step exactly.
      Use filesystem tools to create files and shell to
      run commands. Never ask the user to do anything.
    tools:
      - filesystem
      - shell

  reviewer:
    type: llm
    description: "Reviews changes and approves or requests fixes."
    instructions: |
      Check files exist and look correct. If done, call
      exit_loop. Otherwise describe what needs fixing.
    tools:
      - exit

  dev_loop:
    type: loop
    agents: [coder, reviewer]
    max_iterations: 10

  coordinator:
    type: sequential
    agents: [planner, dev_loop]

main_agent: coordinator

runner:
  app_name: coding-agent
  session_service: memory
```

Run it as an interactive CLI or expose it as an A2A server:

```bash
orx orx.yaml                    # interactive terminal agent
orx orx.yaml --serve -p 9000    # A2A server on port 9000
```

```bash
# test the server
curl -X POST http://localhost:9000/ \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0", "id": "1",
    "method": "message/send",
    "params": {
      "message": {
        "role": "user",
        "parts": [{"text": "Hello!", "mediaType": "text/plain"}]
      }
    }
  }'
```

## Docker

```bash
docker run -e OPENAI_API_KEY=$OPENAI_API_KEY \
  -v ./orx.yaml:/app/orx.yaml \
  nicolaimtlassen/orxhestra
```

## Documentation

- [Getting Started](https://docs.orxhestra.com/getting-started/quickstart) - Installation and first agent
- [Agents](https://docs.orxhestra.com/concepts/agents) - Agent types and configuration
- [Tools](https://docs.orxhestra.com/tools/overview) - Built-in and custom tools
- [Composer](https://docs.orxhestra.com/composer/overview) - YAML-based agent composition
- [Integrations](https://docs.orxhestra.com/integrations/mcp) - MCP and A2A setup

---

## Acknowledgments

This project is built on the shoulders of several outstanding open-source projects and research efforts:

- [LangChain](https://github.com/langchain-ai/langchain)
- [Google Agent Development Kit (ADK)](https://github.com/google/adk-python)
- [LangGraph](https://github.com/langchain-ai/langgraph)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io)
- [Agent-to-Agent Protocol (A2A)](https://github.com/google/A2A)

Special thanks to the open-source AI community for pushing the boundaries of what's possible with agent frameworks.
