#!/bin/bash
# One fresh godelclaw plays one EnvTraverse session, until the environment ends it.
set -euo pipefail
game_alias=$1 model=$2 effort=$3 context_tokens=$4

export HOME=/task/home XDG_STATE_HOME=/task/state CETTA_BIN=/opt/cetta/cetta
mkdir -p "$HOME" /task/workspace /task/logs
cp -R /opt/godelclaw /task/godelclaw
python3 /client/client.py start "$game_alias" > /task/logs/client-start.log 2>&1

finished="python3 -c 'import json; raise SystemExit(not json.load(open(\"/client/.client_session.json\"))[\"terminal\"])'"
cd /task/godelclaw
exec ./run.sh --task /opt/envtraverse/first_message.txt --model "$model" --effort "$effort" \
    --context "$context_tokens" --until "$finished"
