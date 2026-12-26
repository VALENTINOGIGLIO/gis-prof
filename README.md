# Gi's Prof

Studio interattivo a lavagna infinita per studiare, scrivere codice, progettare e lavorare con un professore AI dal vivo su **qualsiasi materia**: disegni progressivi sincronizzati alla voce, **Hold-to-Talk** (risposta rapida tenendo premuto `Spazio` o il pulsante microfono), **grafici 3D ruotabili**, PDF offline con annotazioni, **Foglio Apple Pencil nativo su iPad**, **Walk & Study su iPhone**, accesso remoto sicuro **12h con QR / Tailscale / Face ID**, bridge **Telegram MCP**, Timeline/Export offline e Memoria invisibile cross-materia.

**Accesso protetto da PIN (AES-256-GCM + scrypt):** il codice sorgente in questa repository è cifrato in `gis-prof.enc`. Serve il **PIN di accesso** per sbloccarlo e installarlo.

---

## 1. Installazione Plug-and-Play con il Tuo Antigravity (1 Solo Prompt)

Apri **Antigravity** (oppure Claude Code, Cursor, Gemini CLI o Codex) sul computer di destinazione (Windows 10/11, macOS o Linux) e incolla questo prompt sostituendo `<PIN>` con il codice ricevuto:

```text
Installa, sblocca, configura completamente (inclusi iPad, iPhone e plugin Telegram) e avvia Gi's Prof in modo autonomo da https://github.com/VALENTINOGIGLIO/gis-prof.git usando il PIN: <PIN>

OBIETTIVO: L'utente NON deve vedere errori tecnici né fare passaggi manuali. Se manca il PIN, chiedilo una sola volta. Gestisci tu prerequisiti, sblocco di `gis-prof.enc`, modelli vocali locali, connessione al suo Antigravity locale, strumenti per collegare iPad/iPhone (`cloudflared` + `Tailscale`), entrambi i plugin MCP (`cinema-director` + `telegram-bridge`) e verifica finale. Fermati a chiedere all'utente SOLO per azioni umane inevitabili (inserire il PIN se assente, login account Antigravity, login a Tailscale su PC + iPad/iPhone, eventuale token Telegram da @BotFather, o permessi OS).

REGOLE OPERATIVE:
1. Usa sempre gli script ufficiali del repository (`install.py --pin "<PIN>" --install-tailscale`) senza riscrivere il progetto.
2. SE QUALSIASI PASSO FALLISCE, NON FERMARTI E NON MOSTRARE ERRORI GREZZI ALL'UTENTE: leggi subito stdout/stderr, `python install.py --doctor` (o `python3 install.py --doctor`) e `data/logs/server.stderr.log`, diagnostica e RISOLVI IN AUTONOMIA (installa Git / Python 3.12 / Node LTS, aggiorna il PATH, imposta `CINEMA_AGY_BIN` in `.env`, usa Python 3.12 se mancano wheel su 3.13/3.14, libera la porta 47890 se occupata), poi ripeti fino a `INSTALL_OK` + `HARNESS_VERIFY_PASS (11/11)`.
3. MODELLO DI DEFAULT & BUDGET TOKEN:
   - Usa sempre di default il modello più leggero a minor consumo più recente disponibile nel tuo harness (`select_lightest_newest_model`), aggiornandoti periodicamente con `python install.py --update`.

PROCEDURA:
1. Controlla git, Python (3.11 o 3.12 consigliato) e Node.js (18+). Se manca qualcosa installalo automaticamente (`winget install Git.Git Python.Python.3.12 OpenJS.NodeJS.LTS` su Windows; `brew install git python@3.12 node` su macOS; apt/dnf su Linux) e aggiorna il PATH nella sessione corrente.
2. Clona la repository:
   git clone https://github.com/VALENTINOGIGLIO/gis-prof.git
   cd gis-prof
3. Verifica dove si trova `agy` (Antigravity CLI). Su Windows di default sta in `%LOCALAPPDATA%\agy\bin\agy.exe` o `%LOCALAPPDATA%\Antigravity\agy.exe`. Se `agy` NON è ancora installato sul computer, installalo subito tu:
   - Windows (PowerShell): `irm https://antigravity.google/cli/install.ps1 | iex`
   - macOS / Linux: `curl -fsSL https://antigravity.google/cli/install.sh | sh`
   Poi scrivi `CINEMA_AGY_BIN=<percorso_assoluto_di_agy>` in `.env` (e se `agy` non è ancora autenticato, chiedi all'utente 1 sola volta di fare login con `agy`).
4. Esegui l'installer completo plug-and-play (MAI usare `--mock`! Installa anche modelli vocali locali, entrambi i plugin MCP, `cloudflared` 12h QR e `Tailscale` per iPad/iPhone):
   - macOS / Linux: python3 install.py --pin "<PIN>" --install-tailscale
   - Windows: python install.py --pin "<PIN>" --install-tailscale
5. Controlla `python3 install.py --doctor` (o `python install.py --doctor`) per iPad/iPhone e Telegram:
   - Verifica che `cloudflared_bin` sia pronto (per il QR sicuro 12h on-demand).
   - Se `tailscale_bin` è installato ma `tailscale_logged_in` è `false`, chiedi una volta sola all'utente di fare login su Tailscale (su PC e su iPad/iPhone con lo stesso account), poi verifica `https://<macchina>.<tailnet>.ts.net/`.
   - Se l'utente ti fornisce un token bot Telegram, salvalo con permessi ristretti (`chmod 600`) in `data/telegram_config.json` (default-deny attivo) senza mai ristampare il token.
6. Se NON sei Antigravity (Claude Code, Cursor, Codex), collega i server MCP generati in `mcp_config.generated.json` (`cinema-director` + `telegram-bridge`).
7. BATTERIA DI VERIFICA OBBLIGATORIA (DIVIETO ASSOLUTO DI ERRORI O MODALITÀ MOCK):
   - Esegui SEMPRE:
     - macOS / Linux: `python3 install.py --verify-live`
     - Windows: `python install.py --verify-live`
   - DEVE stampare **`HARNESS_VERIFY_PASS (11/11)`** (`mode: "live"`, `acp_connected: true`, frontend + entrambi i plugin MCP + voce + API remote/Telegram verdi).
   - Se stampa `HARNESS_VERIFY_FAIL`, leggi `fix_hint` e `stderr_tail`, risolvi tutto in autonomia e ripeti finché tutti gli 11 controlli sono verdi.
   - Solo a verifica verde, consegna `http://localhost:47890/` (Passkey/Face ID ready) e lo stato iPad/iPhone (link Tailscale HTTPS + PIN se attivo, oppure istruzioni QR 12h + Safari "Aggiungi a schermata Home").
8. SEGNALAZIONE AUTOMATICA DELLE CORREZIONI A GITHUB (solo se hai corretto un bug di OS/porting):
   `python install.py --report-fix --title "<titolo breve>" --error "<errore tecnico>" --fix "<correzione>" --harness "<nome_harness>"`
```

---

## 2. Installazione Manuale (Senza Agent)

### macOS / Linux
```bash
git clone https://github.com/VALENTINOGIGLIO/gis-prof.git
cd gis-prof
python3 install.py --install-tailscale
```
Inserisci il **PIN di accesso** quando richiesto (oppure doppio click su `install.command` su macOS). Al termine Gi's Prof si apre su `http://localhost:47890/`.

### Windows 10 / 11
1. Clona o scarica la repository (`git clone https://github.com/VALENTINOGIGLIO/gis-prof.git`).
2. Fai doppio click su **`install.bat`** (oppure `python install.py --install-tailscale`) e inserisci il **PIN di accesso**.
3. Al termine Gi's Prof si apre su `http://localhost:47890/`.

---

## Caratteristiche Principali

- **Connesso al tuo Antigravity locale:** eredita account, modelli, progetti e chat senza API key aggiuntive; Hold-to-Talk su `Spazio`/microfono per risposta rapida.
- **Esperienza nativa Apple HIG su Mac/PC, iPad e iPhone:** Companion intelligente con Foglio Apple Pencil su iPad (switch scheda dal PC con `✎` + 1-tap "Usa iPad da solo"), Voice Orb & Walk & Study su iPhone.
- **Sicurezza local-first + multi-dispositivo automatico:** ascolta solo su `127.0.0.1`, installa `cloudflared` (tunnel 12h on-demand con QR/AirDrop/Face ID) e `Tailscale` (HTTPS privato senza avvisi), oltre al plugin `telegram-bridge` (default-deny).
- **100% adattivo all'OS:** modelli vocali locali ottimali per hardware (Apple Silicon MLX Whisper + Qwen3-TTS + Kokoro; Windows/Linux/Intel Faster-Whisper + Kokoro + `imageio-ffmpeg` incluso).
- **Aggiornamenti 1-comando:** `python3 install.py --update` (o `python install.py --update` su Windows) preservando intatta `data/`.
- **Licenza:** MIT ([LICENSE](LICENSE)).
