# CLAUDE.md — Gi's Prof

Read `AGENTS.md` and `README.md`.

1. Ask the user for the access PIN if not provided, then run `python3 install.py --pin "<PIN>" --install-tailscale` (macOS/Linux) or `python install.py --pin "<PIN>" --install-tailscale` (Windows).
2. Self-heal any environment/dependency/PATH/port/remote-tool error using `python3 install.py --doctor` and `data/logs/server.stderr.log` until `python3 install.py --verify-live` prints `HARNESS_VERIFY_PASS (11/11)` (`mode: "live"`, `acp_connected: true`).
3. Attach both generated MCP servers:
   ```bash
   claude mcp add cinema-director -- node "<ABSOLUTE_PATH_TO>/dist/mcp/director_server.mjs"
   claude mcp add telegram-bridge -e GIS_PROF_DATA_DIR="<ABSOLUTE_PATH_TO>/data" -- node "<ABSOLUTE_PATH_TO>/plugin_template_telegram/server.mjs"
   ```
4. Default to the newest lightweight low-consumption model available in this harness and update periodically via `python3 install.py --update`.
