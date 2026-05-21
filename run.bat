@echo off
setlocal

cd /d "%~dp0"

set "PYTHON_EXE=%~dp0venv\Scripts\python.exe"
if not exist "%PYTHON_EXE%" (
    set "PYTHON_EXE=python"
)

echo Starting NetLab...
echo URL: http://localhost:8000
echo.

"%PYTHON_EXE%" run.py

endlocal
