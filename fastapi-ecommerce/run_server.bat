@echo off
set "PROJECT_ROOT=%~dp0"
set "PYTHON_PATH=%PROJECT_ROOT%.venv\Scripts\python.exe"

if not exist "%PYTHON_PATH%" (
    echo Virtual environment python not found at %PYTHON_PATH%
    echo Please run setup first.
    pause
    exit /b
)

echo Starting Uvicorn server...
cd /d "%PROJECT_ROOT%app"
"%PYTHON_PATH%" -m uvicorn main:app --reload
pause
