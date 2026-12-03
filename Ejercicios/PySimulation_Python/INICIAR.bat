@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  where py >nul 2>nul
  if errorlevel 1 (python -m venv .venv) else (py -m venv .venv)
  if errorlevel 1 goto fail
)
".venv\Scripts\python.exe" -c "import numpy,scipy,matplotlib,tkinter" >nul 2>nul
if errorlevel 1 (
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt
  if errorlevel 1 goto fail
)
".venv\Scripts\python.exe" main.py
if errorlevel 1 goto fail
exit /b 0
:fail
echo No se pudo iniciar. Revisa README.md y la instalacion de Python.
pause
exit /b 1
