# godelclaw

Each [GödelClaw](https://github.com/godelclaw/godelclaw) run gets its own project
in `/task/workspace` and state in `/task/state`. The two loops receive the same
instructions and use the same environment client. The completion check reads
the client's terminal flag. Check the environment result separately to tell a
win from a loss.

A move prints the resulting small text observations in both loops. The client
keeps every artifact and lists its path, including larger files and images.
The last line of a successful move or status request is JSON. It includes
`terminal` and a `text` object containing complete short text files up to
4 KiB in total. After a lost reply, check `python3 /client/client.py status`
before choosing another action.

In the English labyrinth, `advance up 2 right` takes at most two actions.
After moving up to an empty tile it goes up again. At a wall it tries
right once. Without the final direction it stops at the wall. A discovery,
an unfamiliar observation or the end of the game stops the plan.
Use it when the ordinary result would leave your next decision unchanged.
Even an empty tile can be the turn toward a remembered exit.
Each move still counts in the game. The plan uses no extra model calls.

The default loop can send images to the model with `read-file`. Iter can use
its Python tool to inspect pixels and report measurements as text. Count
image parts in the actual provider requests when comparing these paths.

```bash
export KIMI_API_KEY=...   # or DEEPSEEK_API_KEY, ANTHROPIC_API_KEY, OPENAI_API_KEY
./run_controller.py --run-config run_config_examples/run_config_agimaze_godelclaw.yaml --run-root RUNS
```

The model name selects the provider. Examples include `kimi:k3.1-pro`,
`deepseek:deepseek-flash`, `claude-opus-5-5`, `openai:NAME`. Its key is passed to
the agent container as an environment variable.

| `agent_parameters` | Default | Meaning |
| --- | --- | --- |
| `mode` | `default` | Use `iter` to run the native GSLT Iter controller |
| `max_calls` | Unset | Positive model submission limit, including retries |
| `timeout_seconds` | Unset | Positive wall-clock budget for the task |
| `model` | Required | Provider and model name |
| `reasoning_effort` | Required | Reasoning effort |
| `context_window_tokens` | `256000` | Context window hint for the default loop. Iter uses its own experience limits. |
| `http_read_timeout_seconds` | `3900` | HTTP response read timeout of the client |

For each comparison, keep the same game, environment seed, model and
budgets. The example allows 60 submissions and 20 minutes per agent.
Run with `mode: default`, then with `mode: iter`, under separate run roots.
Vary the level file across pairs. Changing the seed alone can leave a
pregenerated board unchanged.
Both use `task/workspace/` for the project and `task/state/` for persistent
state. The client startup log is in `task/logs/`.
