@echo off
setlocal
cd /d "%~dp0"

python -m venv .venv
call .venv\Scripts\activate.bat

pip install -r requirements.txt
python scripts\generate_icon.py

python -m PyInstaller ^
  --noconfirm ^
  --onefile ^
  --windowed ^
  --name "PreBoard2-Countdown" ^
  --icon "assets\app_icon.ico" ^
  --add-data "assets\app_icon.png;assets" ^
  countdown_app.py

echo.
echo Build complete: dist\PreBoard2-Countdown.exe
pause