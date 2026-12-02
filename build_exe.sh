#!/usr/bin/env bash
# Linux/macOS: produces a native binary (not Windows .exe). Use build_exe.bat on Windows.
set -euo pipefail
cd "$(dirname "$0")"

python3 -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
pip install -r requirements.txt
python scripts/generate_icon.py

python3 -m PyInstaller \
  --noconfirm \
  --onefile \
  --windowed \
  --name "PreBoard2-Countdown" \
  --add-data "assets/app_icon.png:assets" \
  countdown_app.py

echo "Build complete: dist/PreBoard2-Countdown"