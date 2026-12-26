"""Prepare one fresh godelclaw for one EnvTraverse session."""

from pathlib import Path
import shutil

from src.agent_api import AgentMount, LaunchPreparation
from src.agents.agent_v1.agent.client.client_storage import (
    DEFAULT_HTTP_READ_TIMEOUT_SECONDS, initialize_client_storage, positive_timeout_seconds,
)


CLIENT_SOURCE_DIR = Path(__file__).resolve().parents[1] / "agent_v1" / "agent" / "client"


def prepare_run(
    run_dir: Path,
    server_url: str,
    game_alias: str,
    parsed_run_config: dict[str, object],
    initial_files_dir: Path | None = None,
) -> LaunchPreparation:
    values = [parsed_run_config.get(name) for name in ("model", "reasoning_effort")]
    if not all(isinstance(value, str) and value for value in values):
        raise RuntimeError("model and reasoning_effort are required in run config and must be non-empty strings")
    context_tokens = parsed_run_config.get("context_window_tokens", 256000)
    if type(context_tokens) is not int or context_tokens <= 0:
        raise RuntimeError("context_window_tokens in run config must be a positive integer")

    mode = parsed_run_config.get("mode", "default")
    if mode not in ("default", "iter"):
        raise RuntimeError("mode must be default or iter")
    flags = ["--mode", "iter"] if mode == "iter" else []
    for key, option in (("max_calls", "--max-calls"), ("timeout_seconds", "--timeout")):
        if key in parsed_run_config:
            value = parsed_run_config[key]
            if type(value) is not int or value <= 0:
                raise RuntimeError(f"{key} must be a positive integer")
            flags.extend([option, str(value)])

    client_dir, observations_dir, task_dir = (run_dir / name for name in ("client", "observations", "task"))
    shutil.copytree(CLIENT_SOURCE_DIR, client_dir, ignore=shutil.ignore_patterns("__pycache__"))
    observations_dir.mkdir()
    (task_dir / "workspace").mkdir(parents=True)
    if initial_files_dir is not None:
        shutil.copytree(initial_files_dir, task_dir / "workspace", dirs_exist_ok=True)
    initialize_client_storage(
        client_dir, observations_dir, server_url=server_url, observations_path="/observations",
        http_read_timeout_seconds=positive_timeout_seconds(
            parsed_run_config.get("http_read_timeout_seconds", DEFAULT_HTTP_READ_TIMEOUT_SECONDS),
            "http_read_timeout_seconds",
        ),
    )
    return LaunchPreparation(
        command=[game_alias, *values, str(context_tokens), *flags],
        mounts=[AgentMount(client_dir, "/client"), AgentMount(observations_dir, "/observations"),
                AgentMount(task_dir, "/task")],
    )
