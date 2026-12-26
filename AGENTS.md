# AGENTS.md — Gi's Prof (Encrypted Plug-and-Play Release)

## Autonomous Unlock, Multi-Device Setup, Self-Healing & Multi-Harness Rules

1. **PIN Required:** The source bundle `gis-prof.enc` is encrypted with AES-256-GCM + scrypt. If the user did not supply the access PIN yet, ask them for it once. NEVER attempt to guess or brute-force the PIN.
2. **Zero-Friction Full Install (PC + iPad + iPhone + Telegram):** Run `python3 install.py --pin "<PIN>" --install-tailscale` (macOS/Linux) or `python install.py --pin "<PIN>" --install-tailscale` (Windows).
   - It unlocks `gis-prof.enc` into the local workspace (preserving `data/` and `.env`), installs OS-matched dependencies (`cryptography`, `pypdf`, `imageio-ffmpeg`, `mlx` on Apple Silicon OR `faster-whisper` on Windows/Linux/Intel) and local voice AI models, builds code-split frontend + MCP, installs BOTH Antigravity plugins (`cinema-director` + `telegram-bridge`), installs `cloudflared` (12h QR tunnel) and `Tailscale` (private iPad/iPhone HTTPS), runs all tests, launches local-first (`127.0.0.1:47890`), and opens `http://localhost:47890/`.
3. **Multi-Device iPad/iPhone & Telegram Completion:**
   - Run `python3 install.py --doctor` (or `python install.py --doctor`).
   - Confirm `cloudflared_bin` is ready (for 1-click 12h QR/AirDrop links).
   - If `tailscale_bin` is present and `tailscale_logged_in` is `false`, ask the user once to sign in to Tailscale on this computer and on their iPad/iPhone (same account), then verify `tailscale serve --bg http://127.0.0.1:47890` (`TAILSCALE_BE_CLI=1` on macOS) and share the live `https://<machine>.<tailnet>.ts.net/` URL + 6-digit PIN from `data/access_pin.txt`.
   - If the user provides a `@BotFather` token, save it with restricted permissions (`chmod 600`) in `data/telegram_config.json` (default-deny `allowed_chat_ids: []`) without echoing the raw token.
4. **Self-Healing & Mandatory 11-Check Live Battery (`install.py --verify-live`):** NEVER surface raw technical errors or leave Gi's Prof in `"mode": "mock"`! Always run `python3 install.py --verify-live` (or `python install.py --verify-live` on Windows) before replying and fix EVERY failing check using `fix_hint` and `stderr_tail` until it prints `HARNESS_VERIFY_PASS (11/11)`.
5. **Multi-Harness Default Lightest Model & Auto-Update:** Default to the newest lightweight low-consumption model (`select_lightest_newest_model`) and update cleanly via `python3 install.py --update`.
6. **Non-Antigravity MCP Clients (Claude Code / Cursor / Codex):** attach both servers from `mcp_config.generated.json` (`cinema-director` + `telegram-bridge`) and follow `plugin_template/rules/AGENTS.md`.
7. **Upstream Fix Feedback Loop:** If you fixed an OS/porting issue, run `python install.py --report-fix --title "..." --error "..." --fix "..." --harness "<your_harness>"` after achieving `HARNESS_VERIFY_PASS (11/11)`.
