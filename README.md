# Pre-Board 2 Live Countdown

Desktop exam countdown tracker with a dark UI, gradient backdrop, progress ring for the next paper, day-end timer, and per-subject mini progress bars.

## Run from source

Requires **Python 3.10+** and **Tkinter** (included with most Python installs on Windows).

```bash
pip install pillow   # optional; only needed to regenerate the icon
python scripts/generate_icon.py
python countdown_app.py
```

## Build a Windows `.exe`

Build on **Windows** (PyInstaller targets the OS it runs on):

1. Double-click `build_exe.bat`, or in PowerShell:

```bat
.\build_exe.bat
```

2. Open `dist\PreBoard2-Countdown.exe` — single file, no console window, custom icon.

### Download the built `.exe` (no build needed)

**Direct link (v1.0.2 — use this, not the old `exe-latest` URL):**  
[PreBoard2-Countdown-v1.0.2.exe](https://github.com/vcphweebly-bit/FocusFlow/releases/download/v1.0.2/PreBoard2-Countdown-v1.0.2.exe)

Or open [Releases v1.0.2](https://github.com/vcphweebly-bit/FocusFlow/releases/tag/v1.0.2) and download the **v1.0.2** asset. The window title must show **(v1.0.2)**.

> GitHub Actions **Artifacts** only show a download when you’re **signed in** to GitHub and click the **artifact name** at the bottom of a completed run (it’s easy to miss). Prefer the Releases link above.

If you only have the `.py` file, copy it into this folder as `countdown_app.py` or replace the existing one, then run the batch file again.

## Build on Linux / macOS

```bash
chmod +x build_exe.sh
./build_exe.sh
```

This produces `dist/PreBoard2-Countdown` (not a `.exe`). Use the `.bat` script on Windows for an `.exe`.

## Features

- Live clock and “today ends in” countdown with progress bar
- **Next exam** hero card with animated ring (pulses when &lt; 72 hours)
- Full schedule for all Pre-Board 2 papers at 9:00 AM
- **Always on Top** pin for studying alongside notes

## Edit exam dates

Change the `EXAMS` list at the top of `countdown_app.py`, then rebuild if you use PyInstaller.