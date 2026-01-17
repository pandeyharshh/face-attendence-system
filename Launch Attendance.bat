@echo off
TITLE Face Recognition Launcher
cd /d "%~dp0"

ECHO ========================================================
ECHO       Face Recognition Attendance System Launcher
ECHO ========================================================
ECHO.

ECHO [1/3] Checking for Node.js...
node -v >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    COLOR 0C
    ECHO.
    ECHO [ERROR] Node.js is NOT installed or not in your PATH.
    ECHO.
    ECHO You must install Node.js to run this application.
    ECHO Please download it from: https://nodejs.org/
    ECHO.
    PAUSE
    EXIT /B
)
ECHO [OK] Node.js is installed.

ECHO.
ECHO [2/3] Checking dependencies...
IF NOT EXIST "node_modules" (
    ECHO      Node modules not found. Installing dependencies...
    ECHO      (This may take a minute)
    CALL npm install
    IF %ERRORLEVEL% NEQ 0 (
        COLOR 0C
        ECHO [ERROR] Failed to install dependencies.
        PAUSE
        EXIT /B
    )
    ECHO [OK] Dependencies installed.
) ELSE (
    ECHO [OK] Dependencies already installed.
)

ECHO.
ECHO [3/3] Launching Application...
ECHO.
npm start
