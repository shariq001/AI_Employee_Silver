# Getting Started - AI Employee Bronze Tier

**Total Setup Time:** 2-3 hours
**Skill Level:** Intermediate
**Prerequisites:** Python 3.8+, Claude Code, basic terminal usage

---

## Phase 1: Prerequisites (30 minutes)

### 1. Install Python 3.8 or Higher

Check your Python version:
```bash
python --version
# or
python3 --version
```

If not installed:
- **Windows:** https://www.python.org/downloads/
- **Mac:** `brew install python3`
- **Linux:** `sudo apt install python3`

### 2. Install Claude Code

Claude Code is your AI reasoning engine.

**Option A: npm (Recommended)**
```bash
npm install -g @anthropic/claude-code
claude --version
```

**Option B: Download from Claude**
- Visit https://claude.com/product/claude-code
- Download and install

**Verify installation:**
```bash
which claude
# or (Windows)
where claude
```

### 3. Install Git (Optional but Recommended)

```bash
git --version
# If not installed:
# - Windows: https://git-scm.com/download/win
# - Mac: brew install git
# - Linux: sudo apt install git
```

### 4. Install Obsidian (Recommended for UI)

- Download: https://obsidian.md/download
- Install and launch

---

## Phase 2: Project Setup (30 minutes)

### 1. Clone or Download the Project

```bash
# Option A: Clone from GitHub (if available)
git clone <repository-url>
cd AI_Employee_Bronze

# Option B: Download zip and extract
unzip AI_Employee_Bronze.zip
cd AI_Employee_Bronze
```

### 2. Install Python Dependencies

```bash
# Create virtual environment (optional but recommended)
python -m venv venv

# Activate virtual environment
# Mac/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**What gets installed:**
- `python-dotenv` - Environment variables
- `watchdog` - File system monitoring
- `google-auth-oauthlib` - Gmail API (optional)
- `pytest` - Testing
- Other utilities

### 3. Configure Environment

```bash
# Copy template to actual .env file
cp .env.example .env

# Edit .env with your settings (optional)
# For now, defaults are fine
```

### 4. Verify Vault Structure

The vault should already exist, but verify:

```bash
ls -la AI_Employee_Vault/

# You should see:
# Dashboard.md
# Company_Handbook.md
# Drop/
# Needs_Action/
# Plans/
# Pending_Approval/
# Approved/
# Rejected/
# Done/
# Logs/
```

If missing, create them:
```bash
bash -c 'mkdir -p AI_Employee_Vault/{Drop,Inbox,Needs_Action,Plans,Pending_Approval,Approved,Rejected,Done,Logs}'
```

---

## Phase 3: Quick Start (1 hour)

### Step 1: Start the System

**On Mac/Linux:**
```bash
bash startup.sh
```

**On Windows:**
```bash
startup.bat
```

**Manually (All Platforms):**

Terminal 1 - File System Watcher:
```bash
python watchers/filesystem_watcher.py AI_Employee_Vault AI_Employee_Vault/Drop
```

Terminal 2 - Orchestrator:
```bash
python orchestrator.py AI_Employee_Vault
```

Terminal 3 - Claude:
```bash
claude
```

**Expected Output:**
```
✓ Python 3 found
✓ Dependencies installed
✓ Directories created
✓ File System Watcher started
✓ Orchestrator started
System is running!
```

### Step 2: Test File Drop

In a new terminal:

```bash
# Create a test task
echo "Process this test file" > AI_Employee_Vault/Drop/test_task.txt

# Wait 30-60 seconds for watcher to detect
```

Check if action was created:
```bash
ls AI_Employee_Vault/Needs_Action/
# You should see: FILE_*.md file
```

### Step 3: Process with Claude

In your Claude terminal:

```
/process-inbox
```

Claude should:
1. Read the task from `/Needs_Action`
2. Create a plan in `/Plans`
3. Update `/Logs`

### Step 4: Review Results

```bash
# Check created plan
cat AI_Employee_Vault/Plans/PLAN_*.md

# Check logs
cat AI_Employee_Vault/Logs/2026-02-*.json

# Check dashboard
cat AI_Employee_Vault/Dashboard.md
```

---

## Phase 4: Customization (1 hour)

### 1. Review Company_Handbook.md

Edit your rules:

```bash
# Open in your editor
code AI_Employee_Vault/Company_Handbook.md
# or
nano AI_Employee_Vault/Company_Handbook.md
# or in Obsidian
```

**Key sections to customize:**
- Your business name and email
- Approved contacts
- Payment thresholds
- Sensitive keywords
- Working hours

### 2. Add Your Contacts

Edit `AI_Employee_Vault/Approved_Contacts.md`:

```markdown
| Alice Smith | alice@company.com | Team | CTO |
| Bob Johnson | bob@supplier.com  | Vendor | Software |
```

### 3. Set Business Goals

Edit `AI_Employee_Vault/Business_Goals.md`:

```markdown
## Monthly Goal
- Target: $10,000
- Current: $0
```

### 4. (Optional) Set Up Gmail

To monitor your Gmail:

1. **Go to Google Cloud Console:**
   - https://console.cloud.google.com/
   - Create project "AI Employee"

2. **Enable Gmail API:**
   - Search "Gmail API"
   - Click "Enable"

3. **Create OAuth2 Credentials:**
   - "Create Credentials" → "OAuth client ID"
   - Application type: "Desktop application"
   - Download JSON

4. **Save Credentials:**
   ```bash
   mkdir credentials
   mv ~/Downloads/client_secret_*.json credentials/gmail_credentials.json
   ```

5. **Enable in .env:**
   ```bash
   GMAIL_API_ENABLED=true
   GMAIL_CREDENTIALS_PATH=./credentials/gmail_credentials.json
   ```

6. **Restart with Gmail:**
   ```bash
   python watchers/gmail_watcher.py AI_Employee_Vault credentials/gmail_credentials.json
   ```

---

## Phase 5: Demo & Testing (30 minutes)

### Run the Demo Script

```bash
# On Mac/Linux:
bash demo.sh

# On Windows (in PowerShell):
python demo.sh
```

This will:
1. Create test tasks
2. Simulate Claude processing
3. Create approval requests
4. Show the complete workflow

### Manual Testing Workflow

```bash
# 1. Create a test task
echo "Review this invoice from Client A" > AI_Employee_Vault/Drop/invoice.txt

# 2. Wait for detection (30 seconds)

# 3. Process with Claude
# In Claude terminal: /process-inbox

# 4. Check results
ls AI_Employee_Vault/Plans/
ls AI_Employee_Vault/Logs/

# 5. If approval needed, simulate approval
# Move file to Approved folder
mv AI_Employee_Vault/Pending_Approval/*.md AI_Employee_Vault/Approved/

# 6. Orchestrator will execute and move to Done
ls AI_Employee_Vault/Done/
```

---

## Common Issues & Solutions

### Issue: "Python not found"

**Solution:**
- Verify installation: `python --version`
- Use full path: `python3` instead of `python`
- Add Python to PATH (Windows)

### Issue: "Claude not found"

**Solution:**
```bash
# Reinstall Claude Code
npm install -g @anthropic/claude-code

# Verify
claude --version
```

### Issue: "Module not found" (watchdog, etc.)

**Solution:**
```bash
# Activate virtual environment first
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate      # Windows

# Then install
pip install -r requirements.txt
```

### Issue: "Folder not found"

**Solution:**
```bash
# Create the vault structure
mkdir -p AI_Employee_Vault/{Drop,Inbox,Needs_Action,Plans,Pending_Approval,Approved,Rejected,Done,Logs}
```

### Issue: "Watcher not detecting files"

**Solution:**
1. Check folder permissions: `ls -la AI_Employee_Vault/Drop/`
2. Check watcher is running: Look for output in terminal
3. Check logs: `cat watchers.log`
4. Increase verbosity: Edit watcher script, change `log_level` to DEBUG

### Issue: "Claude commands not working"

**Solution:**
1. Ensure Claude is properly installed: `which claude`
2. Make sure you're in the right directory
3. Check Claude version: `claude --version`

---

## Next Steps

### Day 1: Foundation
- [x] Set up vault structure
- [x] Start watchers and orchestrator
- [x] Process first task with Claude
- [x] Review workflow

### Day 2: Customization
- [ ] Add your business rules (Company_Handbook.md)
- [ ] Add your contacts (Approved_Contacts.md)
- [ ] Set business goals
- [ ] Test approval workflow

### Day 3: Integration (Optional)
- [ ] Set up Gmail (optional)
- [ ] Process real emails
- [ ] Expand monitored folders
- [ ] Schedule regular tasks

### Day 4: Optimization
- [ ] Review audit logs
- [ ] Improve rules based on real tasks
- [ ] Add more watchers
- [ ] Consider upgrading to Silver

---

## Success Checklist

When you can do these, Bronze tier is complete:

- [x] File drops to `/Drop` create action items
- [x] Claude processes `/Needs_Action` tasks
- [x] Plans created in `/Plans`
- [x] Approvals flow through `/Pending_Approval` → `/Approved`
- [x] Tasks move to `/Done` after completion
- [x] All actions logged to `/Logs`
- [x] Dashboard updates automatically
- [x] Company_Handbook.md rules are followed
- [x] No sensitive data stored in vault
- [x] System runs continuously (with watchers)

---

## Getting Help

### Documentation
- **README.md** - Overview and features
- **ARCHITECTURE.md** - Technical design
- **Project Details.md** - Complete hackathon spec

### Community
- **Weekly Zoom:** Wednesdays 10 PM UTC
- **Recording:** https://www.youtube.com/@panaversity
- **Chat:** [Your community channel]

### Debugging
1. Check logs: `cat *.log`
2. Check vault: `ls -la AI_Employee_Vault/`
3. Check processes: `ps aux | grep python`
4. Clear and restart: Kill processes and run startup again

---

## Troubleshooting Commands

```bash
# Check what's running
ps aux | grep -E "python|claude"

# Kill all Python processes
pkill -f "python"

# Check disk usage
du -sh AI_Employee_Vault/

# View recent logs
tail -20 orchestrator.log

# Check for errors
grep ERROR *.log

# List all files in vault
find AI_Employee_Vault -type f

# Count tasks by folder
echo "Needs_Action: $(ls AI_Employee_Vault/Needs_Action | wc -l)"
echo "Plans: $(ls AI_Employee_Vault/Plans | wc -l)"
echo "Done: $(ls AI_Employee_Vault/Done | wc -l)"
```

---

## Performance Tips

1. **Watcher Interval:** Set check interval lower (e.g., 30s) for faster detection
2. **Multiple Monitors:** Run filesystem watcher on multiple folders in parallel
3. **Log Rotation:** Archive old logs to keep system fast
4. **Batch Processing:** Process multiple tasks in one Claude invocation

---

## Ready?

You're all set! Start with Phase 1 and work your way through.

**Questions?** Check README.md or ARCHITECTURE.md

**Ready to build?** Start with Phase 2 setup.

---

**Happy automating! 🤖**

Last Updated: 2026-02-19
