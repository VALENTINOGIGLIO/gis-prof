#!/usr/bin/env python3
"""
Gi's Prof — Encrypted Plug-and-Play Bootstrapper (Windows, macOS, Linux).

Unlocks `gis-prof.enc` with your access PIN (AES-256-GCM + scrypt), extracts the studio
safely without touching `data/` or `.env`, and runs the full plug-and-play installer
(OS-matched local voice AI models, frontend + MCP build, tests, background launch, browser open).
"""
from __future__ import annotations

import argparse
import getpass
import hashlib
import io
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IS_WIN = sys.platform == "win32"
ENC_FILE = ROOT / "gis-prof.enc"
MAGIC = b"GISPROF1"
SCRYPT_N = 1 << 18
SCRYPT_R = 8
SCRYPT_P = 1
PROTECTED_TOP = {".git", ".venv", "data", ".env", "install.py", "gis-prof.enc"}


def venv_python() -> Path:
    return ROOT / ".venv" / ("Scripts" if IS_WIN else "bin") / ("python.exe" if IS_WIN else "python")


def ensure_venv_and_crypto() -> Path:
    vpy = venv_python()
    if not vpy.is_file():
        print("==> Creating Python virtual environment (.venv)...", flush=True)
        subprocess.run([sys.executable, "-m", "venv", str(ROOT / ".venv")], check=True)

    probe = subprocess.run([str(vpy), "-c", "import cryptography"], capture_output=True)
    if probe.returncode != 0:
        print("==> Installing cryptography module for secure AES-256-GCM unlock...", flush=True)
        res = subprocess.run([str(vpy), "-m", "pip", "install", "-q", "cryptography"], check=False)
        if res.returncode != 0:
            uv = shutil.which("uv")
            if uv:
                subprocess.run([uv, "pip", "install", "--python", str(vpy), "cryptography"], check=True)
            else:
                raise SystemExit("[ERROR] Could not install `cryptography` in .venv. Check Python/pip installation.")
    return vpy


def decrypt_and_extract(vpy: Path, pin: str) -> None:
    if not ENC_FILE.is_file():
        raise SystemExit(f"[ERROR] Encrypted bundle not found: {ENC_FILE}")

    helper = (
        "import hashlib, io, os, sys, zipfile\n"
        "from pathlib import Path\n"
        "from cryptography.hazmat.primitives.ciphers.aead import AESGCM\n"
        "root = Path(sys.argv[1]).resolve()\n"
        "enc = (root / 'gis-prof.enc').read_bytes()\n"
        "magic = b'GISPROF1'\n"
        "if not enc.startswith(magic) or len(enc) < 52:\n"
        "    sys.stderr.write('[ERROR] Invalid or corrupted gis-prof.enc bundle.\\n')\n"
        "    sys.exit(3)\n"
        "salt = enc[8:24]\n"
        "nonce = enc[24:36]\n"
        "ct = enc[36:]\n"
        "pin = os.environ.get('GIS_PROF_UNLOCK_PIN', '').strip()\n"
        "key = hashlib.scrypt(pin.encode('utf-8'), salt=salt, n=1<<18, r=8, p=1, maxmem=512*1024*1024, dklen=32)\n"
        "try:\n"
        "    raw = AESGCM(key).decrypt(nonce, ct, magic)\n"
        "except Exception:\n"
        "    sys.stderr.write('[ERROR] PIN errato. Impossibile sbloccare il pacchetto Gi\\'s Prof.\\n')\n"
        "    sys.exit(4)\n"
        "protected = {'.git', '.venv', 'data', '.env', 'install.py', 'gis-prof.enc'}\n"
        "with zipfile.ZipFile(io.BytesIO(raw), 'r') as zf:\n"
        "    for info in zf.infolist():\n"
        "        rel = Path(info.filename)\n"
        "        if rel.is_absolute() or '..' in rel.parts or not rel.parts:\n"
        "            continue\n"
        "        if rel.parts[0] in protected:\n"
        "            continue\n"
        "        dest = (root / rel).resolve()\n"
        "        if not str(dest).startswith(str(root)):\n"
        "            continue\n"
        "        if info.is_dir():\n"
        "            dest.mkdir(parents=True, exist_ok=True)\n"
        "        else:\n"
        "            dest.parent.mkdir(parents=True, exist_ok=True)\n"
        "            dest.write_bytes(zf.read(info))\n"
        "print('UNLOCK_OK', flush=True)\n"
    )
    env = os.environ.copy()
    env["GIS_PROF_UNLOCK_PIN"] = pin.strip()
    res = subprocess.run([str(vpy), "-c", helper, str(ROOT)], env=env)
    if res.returncode != 0:
        sys.exit(res.returncode)


def main() -> None:
    parser = argparse.ArgumentParser(description="Gi's Prof — Encrypted Plug-and-Play Installer.")
    parser.add_argument("--pin", default="", help="Access PIN to unlock gis-prof.enc (or set GIS_PROF_PIN).")
    parser.add_argument("--tier", choices=["low", "medium", "high", "ultra"], default="", help="Token budget tier: low (Free), medium (Balanced), high (Pro), ultra (Max).")
    parser.add_argument("--update", action="store_true", help="Pull latest encrypted release from GitHub, re-unlock, and update (preserves data/).")
    parser.add_argument("--doctor", action="store_true", help="Print diagnostics JSON (if already unlocked) and exit.")
    parser.add_argument("--verify-live", action="store_true", help="Run the 11-check live end-to-end harness verification battery and exit.")
    parser.add_argument("--report-fix", action="store_true", help="Report a sanitized porting error + fix back to GitHub Issues.")
    parser.add_argument("--title", default="")
    parser.add_argument("--error", default="")
    parser.add_argument("--fix", default="")
    parser.add_argument("--harness", default="antigravity")
    parser.add_argument("--install-tailscale", action="store_true", help="Also auto-install Tailscale for private zero-warning iPad/iPhone HTTPS.")
    parser.add_argument("--skip-remote-tools", action="store_true", help="Skip automatic cloudflared / Tailscale setup.")
    parser.add_argument("--skip-tests", action="store_true")
    parser.add_argument("--skip-models", action="store_true")
    parser.add_argument("--no-launch", action="store_true")
    parser.add_argument("--port", type=int, default=47890)
    args = parser.parse_args()

    if sys.version_info < (3, 11):
        print(f"[ERROR] Python 3.11+ is required (found {sys.version.split()[0]}).")
        sys.exit(2)

    inner = ROOT / "install_core.py"
    if args.doctor and inner.is_file():
        vpy = venv_python()
        py = str(vpy) if vpy.is_file() else sys.executable
        sys.exit(subprocess.run([py, str(inner), "--doctor", "--port", str(args.port)]).returncode)

    if args.verify_live and inner.is_file():
        vpy = venv_python()
        py = str(vpy) if vpy.is_file() else sys.executable
        sys.exit(subprocess.run([py, str(inner), "--verify-live", "--port", str(args.port)]).returncode)

    if args.report_fix and inner.is_file():
        sys.exit(
            subprocess.run(
                [
                    sys.executable,
                    str(inner),
                    "--report-fix",
                    "--title",
                    args.title,
                    "--error",
                    args.error,
                    "--fix",
                    args.fix,
                    "--harness",
                    args.harness,
                ]
            ).returncode
        )

    if args.update and (ROOT / ".git").is_dir():
        git_bin = shutil.which("git") or shutil.which("git.exe")
        if git_bin:
            print("==> Pulling latest encrypted release from GitHub...", flush=True)
            subprocess.run([git_bin, "pull", "--ff-only"], cwd=str(ROOT), check=False)

    need_unlock = args.update or (not inner.is_file())
    vpy = ensure_venv_and_crypto()

    if need_unlock:
        env_file = ROOT / ".env"
        saved_pin = ""
        if env_file.is_file():
            for ln in env_file.read_text(encoding="utf-8", errors="ignore").splitlines():
                if ln.strip().startswith("GIS_PROF_PIN="):
                    saved_pin = ln.split("=", 1)[1].strip().strip('"').strip("'")
                    break
        pin = (args.pin or os.environ.get("GIS_PROF_PIN") or saved_pin or "").strip()
        if not pin:
            if sys.stdin.isatty():
                pin = getpass.getpass("Inserisci il PIN di accesso Gi's Prof: ").strip()
            else:
                print("[ERROR] Access PIN required. Re-run with `--pin <PIN>` or set `GIS_PROF_PIN`.", flush=True)
                sys.exit(4)
        print("==> Verifying PIN and unlocking gis-prof.enc (AES-256-GCM + scrypt)...", flush=True)
        decrypt_and_extract(vpy, pin)
        # Save PIN only inside local gitignored .env so future automatic `install.py --update` runs are zero-touch
        if not saved_pin and pin:
            try:
                existing_env = env_file.read_text(encoding="utf-8", errors="ignore") if env_file.is_file() else ""
                if "GIS_PROF_PIN=" not in existing_env:
                    with env_file.open("a", encoding="utf-8") as ef:
                        if existing_env and not existing_env.endswith("\n"):
                            ef.write("\n")
                        ef.write(f"GIS_PROF_PIN={pin}\n")
            except Exception:
                pass

    forward = [str(vpy), str(inner), "--port", str(args.port)]
    if args.tier:
        forward.extend(["--tier", args.tier])
    if args.install_tailscale:
        forward.append("--install-tailscale")
    if args.skip_remote_tools:
        forward.append("--skip-remote-tools")
    if args.skip_tests:
        forward.append("--skip-tests")
    if args.skip_models:
        forward.append("--skip-models")
    if args.no_launch:
        forward.append("--no-launch")
    sys.exit(subprocess.run(forward, cwd=str(ROOT)).returncode)


if __name__ == "__main__":
    main()
