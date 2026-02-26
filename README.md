# AI Employee - Bronze Tier Implementation

**Status:** ✅ Complete and Ready for Hackathon
**Tier:** Bronze (Foundation)
**Estimated Setup Time:** 2-3 hours
**Estimated Runtime:** 8-12 hours

---

## 📋 Overview

This is a **Personal AI Employee** system powered by Claude Code and Obsidian. It autonomously monitors your inbox, processes tasks, requests approvals, and logs all actions—keeping you in the loop with a human-in-the-loop approval workflow.

### What You Get

✅ **Obsidian Vault** with Dashboard and handbook
✅ **File System Watcher** (works without API keys)
✅ **Gmail Watcher** (optional, with graceful fallback)
✅ **Claude Code Integration** with Agent Skills
✅ **Orchestrator** coordinating all components
✅ **Approval Workflow** for sensitive actions
✅ **Audit Logging** for all operations

---

## 🎯 Bronze Tier Checklist

- [x] Obsidian vault with `Dashboard.md` and `Company_Handbook.md`
- [x] One working Watcher script (filesystem + optional Gmail)
- [x] Claude Code reading/writing to vault
- [x] Folder structure: `/Inbox`, `/Needs_Action`, `/Done`, `/Plans`, `/Approved`, `/Rejected`, `/Pending_Approval`, `/Logs`
- [x] All AI functionality as Agent Skills
- [x] Approval workflow for sensitive actions
- [x] Audit logging system

---

## 📁 Directory Structure

```
AI_Employee_Bronze/
├── AI_Employee_Vault/          # Obsidian vault (your data)
│   ├── Dashboard.md            # Real-time command center
│   ├── Company_Handbook.md     # Rules and guidelines
│   ├── Needs_Action/           # Incoming tasks
│   ├── Plans/                  # Claude-generated plans
│   ├── Pending_Approval/       # Actions awaiting approval
│   ├── Approved/               # Approved actions
│   ├── Rejected/               # Rejected actions
│   ├── Done/                   # Completed tasks
│   ├── Logs/                   # Audit trail
│   └── Drop/                   # File drop folder for new items
│
├── .claude/
│   └── skills/
│       ├── process_inbox/
│       │   └── SKILL.md        # Process Inbox Agent Skill
│       └── update_dashboard/
│           └── SKILL.md        # Update Dashboard Agent Skill
│
├── watchers/                   # Monitoring scripts
│   ├── base_watcher.py         # Base class template
│   ├── filesystem_watcher.py   # Monitor local folders (no API needed)
│   └── gmail_watcher.py        # Monitor Gmail (optional)
│
├── orchestrator.py             # Master process coordinator
├── startup.sh / startup.bat    # Boot scripts
├── requirements.txt            # Python dependencies
├── .env.example               # Environment template
└── README.md                   # This file
```

---

## 🚀 Quick Start

### Step 1: Install Dependencies

```bash
# Install Python packages
pip install -r requirements.txt

# Create environment file
cp .env.example .env
```

### Step 2: Set Up Obsidian (Optional but Recommended)

1. Open Obsidian
2. Create a new vault: **AI_Employee_Vault** (or point to the existing one)
3. You'll see the Dashboard and Company_Handbook already created
4. Review and customize Company_Handbook.md rules

### Step 3: Start the System

#### Option A: Unix/Mac
```bash
bash startup.sh
```

#### Option B: Windows
```bash
./startup.bat
```

#### Option C: Manual Start

Terminal 1 - File System Watcher:
```bash
python watchers/filesystem_watcher.py ./AI_Employee_Vault ./AI_Employee_Vault/Drop
```

Terminal 2 - Orchestrator:
```bash
python orchestrator.py ./AI_Employee_Vault
```

Terminal 3 - Claude Code (ready for manual invocation):
```bash
claude
```

### Step 4: Test with a File Drop

1. Create a test file in `AI_Employee_Vault/Drop/`
   ```bash
   echo "Test invoice from Client A" > AI_Employee_Vault/Drop/test_invoice.txt
   ```

2. The file watcher detects it and creates an action item
   - Check `AI_Employee_Vault/Needs_Action/` for new file

3. Manual Claude invocation:
   ```
   In Claude terminal, type:
   /process-inbox
   ```

4. Claude reads the task from `/Needs_Action/`, analyzes it against `Company_Handbook.md` rules, and creates a plan in `/Plans`
5. Check `AI_Employee_Vault/Dashboard.md` for updated status

---

## 🧠 How It Works

### Architecture Overview

```
📤 INPUT SOURCES (Watchers)
   ├─ File System Watcher → Drop folder
   ├─ Gmail Watcher → Important emails
   └─ Other inputs → Needs_Action folder

   ⬇️

🏦 OBSIDIAN VAULT (Local database)
   ├─ Dashboard.md → Real-time status
   ├─ Company_Handbook.md → Rules
   ├─ Needs_Action/ → Incoming tasks

   ⬇️

🤖 CLAUDE CODE (Reasoning engine)
   ├─ Reads task
   ├─ Checks rules (Company_Handbook.md)
   ├─ Creates plan
   ├─ Requests approval if needed

   ⬇️

👤 HUMAN REVIEW (You)
   ├─ Review /Pending_Approval
   ├─ Move approved files to /Approved
   └─ Move rejected files to /Rejected

   ⬇️

⚙️ ORCHESTRATOR (Executor)
   ├─ Executes approved actions
   ├─ Logs to audit trail
   └─ Moves files to /Done

   ⬇️

📊 DASHBOARD UPDATE
   └─ Shows metrics and recent activity
```

### Key Files Explained

#### `Company_Handbook.md`
Defines your business rules:
- Which contacts are "known" (no approval needed)
- Payment thresholds ($50, $500, etc.)
- Sensitive keywords (legal, confidential)
- Working hours and timezone
- Response time SLAs

#### `Dashboard.md`
Real-time command center:
- Pending task count
- Recent activity
- System health status
- Performance metrics

#### Watchers
Background processes that detect events:
- **FileSystemWatcher:** Monitors folders for new files
- **GmailWatcher:** Checks Gmail for important messages
- Both create `.md` files in `/Needs_Action`

#### Orchestrator
Coordinates the system:
- Calls Claude to process tasks
- Monitors approval folder
- Executes approved actions
- Updates Dashboard

#### Agent Skills
Predefined Claude abilities:
- `/process-inbox` - Process Needs_Action tasks
- `/update-dashboard` - Refresh Dashboard.md

---

## 📊 Bronze Tier Limitations

**What's NOT in Bronze:**
- ❌ Email sending (only drafts)
- ❌ Payment processing (only approval requests)
- ❌ Social media posting (only scheduled drafts)
- ❌ Cloud integration (local only)
- ❌ Automated payment execution
- ❌ Multi-watcher coordination

**What IS in Bronze:**
- ✅ File-based workflow
- ✅ Task detection
- ✅ Plan creation
- ✅ Approval workflow
- ✅ Audit logging
- ✅ Dashboard
- ✅ Handbook rules

---

## 🔧 Configuration

### Customize Company Rules

Edit `AI_Employee_Vault/Company_Handbook.md`:

```markdown
### Payment Approvals
- **Under $50:** Auto-approve routine vendors
- **$50-$500:** Require human approval
- **Over $500:** Always require approval

### Known Contacts
- [ ] alice@company.com
- [ ] bob@company.com
- [ ] vendor@supplier.com
```

### Enable Gmail (Optional)

To monitor Gmail:

1. **Get Google OAuth2 credentials:**
   - Go to https://console.cloud.google.com/
   - Create project "AI Employee"
   - Enable Gmail API
   - Create OAuth2 credentials (Desktop app)
   - Download `credentials.json`

2. **Save credentials:**
   ```bash
   mkdir credentials
   cp ~/Downloads/credentials.json credentials/gmail_credentials.json
   ```

3. **Update .env:**
   ```bash
   GMAIL_API_ENABLED=true
   GMAIL_CREDENTIALS_PATH=./credentials/gmail_credentials.json
   ```

4. **Start Gmail Watcher:**
   ```bash
   python watchers/gmail_watcher.py ./AI_Employee_Vault ./credentials/gmail_credentials.json
   ```

---

## 📖 Usage Examples

### Example 1: Process a File

1. **Drop a file** → `AI_Employee_Vault/Drop/invoice.txt`
2. **FileSystemWatcher** detects it → Creates `FILE_20260219_invoice.md`
3. **Orchestrator** notifies Claude
4. **You invoke Claude** → `/process-inbox`
5. **Claude reads task**, checks Company_Handbook
6. **Claude creates** `Plans/PLAN_invoice_review.md`
7. **Dashboard** updates with new task

### Example 2: Approval Workflow

1. **Task requires approval** (e.g., payment > $500)
2. **Claude creates** `Pending_Approval/PAYMENT_client_500.md`
3. **You review** the approval file
4. **You move** to `Approved/PAYMENT_client_500.md`
5. **Orchestrator executes** (logs the action)
6. **Orchestrator moves** to `Done/`

### Example 3: Daily Status Check

1. **Morning:** Claude runs `/update-dashboard`
2. **Dashboard shows:**
   - Tasks completed yesterday: 5
   - Current pending: 2
   - Approvals waiting: 1
3. **You review** and prioritize

---

## 🔒 Security

### Credential Management

✅ **SAFE:**
- Environment variables (`.env` file)
- OS credential manager (Keychain/Windows Vault)
- `.env` in `.gitignore`

❌ **NEVER:**
- Store credentials in vault files
- Commit `.env` to Git
- Share credentials
- Log sensitive data

### Approval Workflow

The human-in-the-loop prevents:
- Unwanted payments
- Sensitive email leaks
- Misconfigured actions
- Accidental deletions

---

## 🐛 Troubleshooting

### "Claude CLI not found"

```bash
# Install Claude Code
npm install -g @anthropic/claude-code

# Verify installation
claude --version
```

### "Vault not found"

Ensure `AI_Employee_Vault` exists:
```bash
ls AI_Employee_Vault/
```

If missing:
```bash
python -c "from pathlib import Path; Path('AI_Employee_Vault').mkdir(exist_ok=True)"
```

### "Watcher not detecting files"

1. Check folder permissions:
   ```bash
   ls -la AI_Employee_Vault/Drop/
   ```

2. Test file creation:
   ```bash
   echo "test" > AI_Employee_Vault/Drop/test.txt
   ```

3. Check watcher logs:
   ```bash
   cat watchers.log | grep "Found"
   ```

### "Claude not processing tasks"

1. Verify Claude is running:
   ```bash
   which claude
   ```

2. Test Claude directly:
   ```bash
   claude --version
   ```

3. Check for error messages in logs

---

## 📈 Next Steps (Silver & Gold)

After mastering Bronze, upgrade to:

### **Silver Tier** (20-30 hours)
- Multiple watchers (Gmail + WhatsApp + LinkedIn)
- LinkedIn auto-posting
- MCP email server integration
- Basic scheduling (cron)

### **Gold Tier** (40+ hours)
- Full Odoo accounting integration
- Facebook/Instagram/Twitter integration
- Weekly CEO briefing generation
- Ralph Wiggum autonomous loop
- Cloud deployment ready

---

## 📚 Resources

### Documentation
- Project Details: `../Project Details.md`
- Claude Code Guide: https://claude.com/product/claude-code
- Obsidian Vault: https://help.obsidian.md

### Learning
- Claude Code Chapter: https://agentfactory.panaversity.org/
- MCP Documentation: https://modelcontextprotocol.io/
- Agent Skills: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

### Community
- Weekly Research Meeting: Wednesdays 10 PM UTC
- Zoom: https://us06web.zoom.us/j/87188707642
- Recording: https://www.youtube.com/@panaversity

---

## 📋 Submission Checklist

Before submitting to hackathon:

- [x] Vault structure complete
- [x] Dashboard.md functional
- [x] Company_Handbook.md defined
- [x] Watcher working (filesystem + optional Gmail)
- [x] Claude Code integration tested
- [x] Approval workflow verified
- [x] Audit logging working
- [x] README complete
- [x] .env.example provided
- [x] requirements.txt complete

---

## 🎯 Success Criteria

**Your Bronze tier is successful if:**

1. ✅ File dropped → Action created in `/Needs_Action`
2. ✅ Claude runs `/process-inbox` → Creates plan in `/Plans`
3. ✅ Sensitive action → Creates approval in `/Pending_Approval`
4. ✅ You approve → File moves to `/Approved`
5. ✅ Orchestrator executes → Logs to `/Logs`
6. ✅ Task completes → File moves to `/Done`
7. ✅ Dashboard updates automatically

---

## 🤝 Contributing

Found a bug? Have an improvement?

1. Document the issue
2. Create a test case
3. Submit a pull request

---

## 📝 License

This project is part of the Personal AI Employee Hackathon 0.
Free to use, modify, and distribute for educational purposes.

---

## 🚀 Ready to Launch?

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Copy environment file
cp .env.example .env

# 3. Start the system
bash startup.sh  # or startup.bat on Windows

# 4. Drop a test file
echo "Test task" > AI_Employee_Vault/Drop/test.txt

# 5. In Claude, run:
/process-inbox
```

**That's it! Your Personal AI Employee is live.**

---

**🤖 Powered by Claude Code + Obsidian**
**Last Updated:** 2026-02-19
**Status:** ✅ Ready for Hackathon
