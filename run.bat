@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>&1
if %errorlevel% equ 0 (
    set "PYTHON=py -3"
) else (
    set "PYTHON=python"
)

if not exist ".venv\Scripts\python.exe" (
    echo Creating virtual environment...
    %PYTHON% -m venv .venv
    if errorlevel 1 (
        echo.
        echo Could not create the virtual environment.
        echo Install Python 3.10 or newer and try again.
        pause
        exit /b 1
    )
)

echo Installing requirements...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo Could not install the requirements.
    pause
    exit /b 1
)

if not exist ".env" (
    echo Creating a blank .env file...
    > .env echo GOOGLE_API_KEY=
    >> .env echo PUSHOVER_USER=
    >> .env echo PUSHOVER_TOKEN=
)

where curl >nul 2>&1
start "" http://127.0.0.1:7860

".venv\Scripts\python.exe" app.py

if errorlevel 1 (
    echo.
    echo The app stopped with an error.
    pause
)
endlocal
