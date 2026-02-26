@echo off
REM AI Employee - Bronze Tier Startup Script (Windows)
REM Usage: startup.bat

setlocal enabledelayedexpansion

echo.
echo 🚀 AI Employee System Startup
echo ==============================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Python 3 is required but not installed
    echo   Install from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✓ Python 3 found
echo.

REM Check if required packages are installed
echo 📦 Checking dependencies...
pip show pathlib >nul 2>&1
if errorlevel 1 (
    echo 📥 Installing required packages...
    pip install -r requirements.txt
)
echo ✓ Dependencies installed
echo.

REM Create necessary directories
echo 📁 Setting up directories...
if not exist "AI_Employee_Vault\Drop" mkdir "AI_Employee_Vault\Drop"
if not exist "AI_Employee_Vault\Inbox" mkdir "AI_Employee_Vault\Inbox"
if not exist "AI_Employee_Vault\Needs_Action" mkdir "AI_Employee_Vault\Needs_Action"
if not exist "AI_Employee_Vault\Plans" mkdir "AI_Employee_Vault\Plans"
if not exist "AI_Employee_Vault\Pending_Approval" mkdir "AI_Employee_Vault\Pending_Approval"
if not exist "AI_Employee_Vault\Approved" mkdir "AI_Employee_Vault\Approved"
if not exist "AI_Employee_Vault\Rejected" mkdir "AI_Employee_Vault\Rejected"
if not exist "AI_Employee_Vault\Done" mkdir "AI_Employee_Vault\Done"
if not exist "AI_Employee_Vault\Logs" mkdir "AI_Employee_Vault\Logs"
if not exist "watchers" mkdir "watchers"
if not exist "logs" mkdir "logs"

echo ✓ Directories created
echo.

REM Copy .env if not exists
if not exist ".env" (
    echo 📋 Creating .env from template...
    copy ".env.example" ".env"
    echo ⚠ Please edit .env with your configuration
)
echo.

REM Check Claude Code installation
echo 🤖 Checking Claude Code...
where claude >nul 2>&1
if errorlevel 1 (
    echo ⚠ Claude Code not found
    echo   Install with: npm install -g @anthropic/claude-code
    echo   Or download from: https://claude.com/product/claude-code
)
echo.

echo 🎯 Starting AI Employee Components
echo ====================================
echo.

REM Start File System Watcher in new window
echo 🔍 Starting File System Watcher...
start "File System Watcher" python watchers/filesystem_watcher.py AI_Employee_Vault AI_Employee_Vault\Drop
echo ✓ File System Watcher started
echo.

REM Start Orchestrator in new window
echo ⚙️  Starting Orchestrator...
start "Orchestrator" python orchestrator.py AI_Employee_Vault
echo ✓ Orchestrator started
echo.

REM Optional: Check for Gmail configuration
for /f "tokens=*" %%i in (.env) do (
    if "%%i"=="GMAIL_API_ENABLED=true" (
        if exist "credentials\gmail_credentials.json" (
            echo 📧 Starting Gmail Watcher...
            start "Gmail Watcher" python watchers/gmail_watcher.py AI_Employee_Vault credentials\gmail_credentials.json
            echo ✓ Gmail Watcher started
        ) else (
            echo ⚠ Gmail enabled but credentials not found
        )
    )
)

echo.
echo ✅ System is running!
echo.
echo 📊 Dashboard: AI_Employee_Vault\Dashboard.md
echo 📋 Handbook: AI_Employee_Vault\Company_Handbook.md
echo 📁 Inbox: AI_Employee_Vault\Needs_Action\
echo.
echo Next steps:
echo 1. Open Obsidian and add AI_Employee_Vault as a vault
echo 2. Review Company_Handbook.md and customize rules
echo 3. Drop test files in AI_Employee_Vault\Drop\
echo 4. Open another terminal and run: claude
echo 5. In Claude, type: /process-inbox
echo.
echo Logs:
echo   - logs\orchestrator.log
echo   - logs\filesystem_watcher.log
echo   - logs\gmail_watcher.log (if enabled)
echo.
echo Watcher windows should appear. Press Ctrl+C in each to stop them.
echo.
pause
