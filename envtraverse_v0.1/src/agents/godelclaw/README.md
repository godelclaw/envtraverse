# godelclaw

One fresh [godelclaw](https://github.com/godelclaw/godelclaw) plays one session:
default configuration and soul, empty memory, its own loop, and the same client
and instructions as `agent_v1`. `run_task.sh` starts the session and leaves the
rest to godelclaw's own `run.sh --task`: the instructions are the agent's first
message, and the run stops when the environment reports that it is finished.
Reading an image file shows the agent the image, for the environments that give
their observations as pictures.

```bash
export KIMI_API_KEY=...   # or DEEPSEEK_API_KEY, ANTHROPIC_API_KEY, OPENAI_API_KEY
./run_controller.py --run-config run_config_examples/run_config_agimaze_godelclaw.yaml --run-root RUNS
```

The provider comes from the model's name: `kimi:k3.1-pro`,
`deepseek:deepseek-flash`, `claude-opus-5-5`, `openai:NAME`. Its key is passed to
the agent container as an environment variable.

| `agent_parameters` | Default | Meaning |
| --- | --- | --- |
| `model` | Required | Provider and model name |
| `reasoning_effort` | Required | Reasoning effort |
| `context_window_tokens` | `256000` | How long the conversation may grow before its older part is summarized |
| `http_read_timeout_seconds` | `3900` | HTTP response read timeout of the client |

Everything the agent wrote is kept under the run's `task/` directory: logs in
`logs/`, its work in `workspace/`, its state in `state/`.
