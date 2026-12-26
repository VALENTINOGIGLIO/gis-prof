#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 install.py "$@"
echo ""
read -r -p "Premi Invio per chiudere..."
