FROM ubuntu:24.04

# Public source and build path from the pinned application's own README/Dockerfile.
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential git pkg-config python3 python3-requests ca-certificates \
    libgmp-dev libcurl4-openssl-dev libpcre2-dev libsqlite3-dev libyaml-dev \
    && rm -rf /var/lib/apt/lists/*

RUN git clone https://github.com/godelclaw/godelclaw.git /opt/godelclaw \
    && git -C /opt/godelclaw checkout --detach d102f38b5ce37bad35523a7f870373809dc10a18 \
    && test "$(git -C /opt/godelclaw rev-parse HEAD)" = d102f38b5ce37bad35523a7f870373809dc10a18 \
    && test "$(cat /opt/godelclaw/CETTA_REF)" = c2de7fc1667718ea8c8f37e6a1fbc3445458ec20
WORKDIR /opt/godelclaw
RUN ./scripts/build_cetta.sh --prefix /opt/cetta \
    && test -x /opt/cetta/cetta && test -x /opt/cetta/cetta-space-service \
    && test -x /opt/cetta/cetta-value-worker && test -r src/input_ledger_server.metta \
    && rm -rf .build .git

# Tools the agent may use in its own workspace.
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-numpy python3-scipy python3-networkx python3-pil curl sudo procps \
    && rm -rf /var/lib/apt/lists/*

COPY agents/godelclaw/run_task.sh agents/godelclaw/first_message.txt agents/godelclaw/advance agents/godelclaw/advance.metta /opt/envtraverse/
RUN /opt/cetta/cetta --quiet --lang petta --profile extended --import-mode ancestor-walk --no-results \
        /opt/godelclaw/modes/intent/compile.metta > /opt/envtraverse/Plan.tcalc \
    && test -s /opt/envtraverse/Plan.tcalc \
    && chmod -R a+rX /opt/envtraverse

ARG USER_ID=1000
ARG GROUP_ID=1000
RUN if id ubuntu >/dev/null 2>&1; then userdel -r ubuntu || true; fi \
    && if getent group ubuntu >/dev/null 2>&1; then groupdel ubuntu || true; fi \
    && if ! getent group ${GROUP_ID} >/dev/null 2>&1; then groupadd -g ${GROUP_ID} user; fi \
    && useradd -m -u ${USER_ID} -g ${GROUP_ID} -s /bin/bash user \
    && echo "user ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/user

USER user
WORKDIR /task
ENTRYPOINT ["bash", "/opt/envtraverse/run_task.sh"]
