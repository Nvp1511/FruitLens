@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  py -3.12 -m venv .venv || goto failed
)
if not exist ".venv\ready" (
  .venv\Scripts\python.exe -m pip install -r requirements.txt || goto failed
  echo ok>.venv\ready
)
.venv\Scripts\python.exe launch.py || goto failed
exit /b 0
:failed
echo Check Python 3.12 x64, Internet and README.md
pause
exit /b 1
