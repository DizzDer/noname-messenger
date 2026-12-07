@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
if exist ".python\python.exe" (
  echo Қосымша дайын. Көрсетілім үшін start_demo.bat файлын ашыңыз.
  exit /b 0
)
if not exist ".venv\Scripts\python.exe" (
  where py >nul 2>&1
  if errorlevel 1 (
    python -m venv .venv
  ) else (
    py -3 -m venv .venv
  )
)
if not exist ".venv\Scripts\python.exe" (
  echo Python ортасы жасалмады. Python 3.10 немесе жаңарақ нұсқасын орнатыңыз.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
  echo Орнату аяқталмады. Python 3.10 немесе жаңарақ нұсқасын және интернетті тексеріңіз.
  pause
  exit /b 1
)
echo Дайын. Бір компьютердегі көрсетілім үшін start_demo.bat файлын ашыңыз.
pause
