#!/bin/bash
# AI Employee - Bronze Tier Startup Script (Unix/Mac)
# Usage: bash startup.sh

set -e

echo "🚀 AI Employee System Startup"
echo "=============================="
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}✗ Python 3 is required but not installed${NC}"
    echo "  Install from: https://www.python.org/downloads/"
    exit 1
fi

echo -e "${GREEN}✓ Python 3 found${NC}"
echo ""

# Check if required packages are installed
echo "📦 Checking dependencies..."
if ! python3 -m pip show pathlib > /dev/null; then
    echo -e "${YELLOW}📥 Installing required packages...${NC}"
    pip install -r requirements.txt
fi
echo -e "${GREEN}✓ Dependencies installed${NC}"
echo ""

# Create necessary directories
echo "📁 Setting up directories..."
mkdir -p AI_Employee_Vault/Drop
mkdir -p AI_Employee_Vault/Inbox
mkdir -p AI_Employee_Vault/Needs_Action
mkdir -p AI_Employee_Vault/Plans
mkdir -p AI_Employee_Vault/Pending_Approval
mkdir -p AI_Employee_Vault/Approved
mkdir -p AI_Employee_Vault/Rejected
mkdir -p AI_Employee_Vault/Done
mkdir -p AI_Employee_Vault/Logs
mkdir -p watchers
mkdir -p logs

echo -e "${GREEN}✓ Directories created${NC}"
echo ""

# Copy .env if not exists
if [ ! -f .env ]; then
    echo "📋 Creating .env from template..."
    cp .env.example .env
    echo -e "${YELLOW}⚠ Please edit .env with your configuration${NC}"
fi
echo ""

# Check Claude Code installation
echo "🤖 Checking Claude Code..."
if ! command -v claude &> /dev/null; then
    echo -e "${YELLOW}⚠ Claude Code not found${NC}"
    echo "  Install with: npm install -g @anthropic/claude-code"
    echo "  Or download from: https://claude.com/product/claude-code"
fi
echo ""

# Start components
echo "🎯 Starting AI Employee Components"
echo "===================================="
echo ""

# Function to cleanup on exit
cleanup() {
    echo ""
    echo -e "${YELLOW}🛑 Shutting down...${NC}"
    # Kill all background processes
    jobs -p | xargs kill 2>/dev/null || true
    echo -e "${GREEN}✓ Shutdown complete${NC}"
}

trap cleanup EXIT SIGINT SIGTERM

# Start File System Watcher
echo "🔍 Starting File System Watcher..."
python3 watchers/filesystem_watcher.py AI_Employee_Vault AI_Employee_Vault/Drop > logs/filesystem_watcher.log 2>&1 &
WATCHER_PID=$!
echo -e "${GREEN}✓ File System Watcher started (PID: $WATCHER_PID)${NC}"
echo ""

# Start Orchestrator
echo "⚙️  Starting Orchestrator..."
python3 orchestrator.py AI_Employee_Vault > logs/orchestrator.log 2>&1 &
ORCHESTRATOR_PID=$!
echo -e "${GREEN}✓ Orchestrator started (PID: $ORCHESTRATOR_PID)${NC}"
echo ""

# Optional: Start Gmail Watcher if enabled
if grep -q "GMAIL_API_ENABLED=true" .env; then
    if [ -f "credentials/gmail_credentials.json" ]; then
        echo "📧 Starting Gmail Watcher..."
        python3 watchers/gmail_watcher.py AI_Employee_Vault credentials/gmail_credentials.json > logs/gmail_watcher.log 2>&1 &
        GMAIL_PID=$!
        echo -e "${GREEN}✓ Gmail Watcher started (PID: $GMAIL_PID)${NC}"
    else
        echo -e "${YELLOW}⚠ Gmail enabled but credentials not found${NC}"
    fi
fi

echo ""
echo "✅ System is running!"
echo ""
echo "📊 Dashboard: AI_Employee_Vault/Dashboard.md"
echo "📋 Handbook: AI_Employee_Vault/Company_Handbook.md"
echo "📁 Inbox: AI_Employee_Vault/Needs_Action/"
echo ""
echo "Next steps:"
echo "1. Open Obsidian and add AI_Employee_Vault as a vault"
echo "2. Review Company_Handbook.md and customize rules"
echo "3. Drop test files in AI_Employee_Vault/Drop/"
echo "4. Open another terminal and run: claude"
echo "5. In Claude, type: /process-inbox"
echo ""
echo "Logs:"
echo "  - orchestrator.log"
echo "  - filesystem_watcher.log"
echo "  - gmail_watcher.log (if enabled)"
echo ""
echo "Press Ctrl+C to stop the system"
echo ""

# Keep running
wait

