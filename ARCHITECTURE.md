# AI Employee - Bronze Tier Architecture

**Version:** 1.0
**Date:** 2026-02-19
**Status:** Complete

---

## System Overview

The AI Employee Bronze tier is a local-first, autonomous agent system built on three core pillars:

1. **Perception** - Watchers detect events and create tasks
2. **Reasoning** - Claude Code processes tasks and creates plans
3. **Action** - Orchestrator executes approved actions

---

## Component Architecture

### 1. Perception Layer (Watchers)

```
External Sources
    ├─ Local Files (Drop folder)
    ├─ Gmail API (optional)
    └─ File System Events
        │
        ▼
    Watchers (Python)
    ├─ FileSystemWatcher
    ├─ GmailWatcher
    └─ BaseWatcher (abstract)
        │
        ▼
    Creates .md files
        │
        ▼
    Obsidian Vault
    /Needs_Action/
```

**Key Files:**
- `watchers/base_watcher.py` - Abstract base class
- `watchers/filesystem_watcher.py` - Monitors local folders
- `watchers/gmail_watcher.py` - Monitors Gmail (optional)

**Responsibilities:**
- Monitor data sources
- Create action items in `/Needs_Action`
- Log detected events
- Handle retries on failure

---

### 2. Reasoning Layer (Claude Code)

```
Obsidian Vault
    │
    ├─ Dashboard.md (status)
    ├─ Company_Handbook.md (rules)
    ├─ Needs_Action/ (tasks)
    └─ Approved_Contacts.md (reference)
        │
        ▼
    Claude Code
    ├─ Skill: /process-inbox
    └─ Skill: /update-dashboard
        │
        ├─ Read task
        ├─ Check rules
        ├─ Create plan
        └─ Request approval
        │
        ▼
    Creates/Updates files
    ├─ /Plans/*.md (task plans)
    ├─ /Pending_Approval/*.md (approval requests)
    └─ /Logs/*.json (audit trail)
```

**Key Components:**
- `.claude/skills/process_inbox/SKILL.md` - Main task processor
- `.claude/skills/update_dashboard/SKILL.md` - Status updater
- `Company_Handbook.md` - Decision rules

**Decision Logic:**
```python
IF sensitive_keyword in task:
    REQUIRE_APPROVAL()
ELIF payment > threshold:
    REQUIRE_APPROVAL()
ELIF unknown_sender:
    REQUIRE_APPROVAL()
ELSE:
    CREATE_PLAN()
```

---

### 3. Action Layer (Orchestrator)

```
Orchestrator.py
    │
    ├─ Check /Needs_Action
    │   └─ Trigger Claude
    │
    ├─ Check /Approved
    │   ├─ Execute action
    │   └─ Log to /Logs
    │
    ├─ Update Dashboard.md
    │
    └─ Move files to /Done
        │
        ▼
    External Systems
    (Email, Payment, Social)
```

**Key Files:**
- `orchestrator.py` - Master coordinator

**Responsibilities:**
- Trigger Claude for new tasks
- Monitor approval folder
- Execute approved actions
- Update dashboard
- Maintain audit log

---

## Data Flow

### Complete Task Processing Workflow

```
1. FILE DROP
   ├─ User drops file to Drop/ folder
   └─ FileSystemWatcher detects
        │
        ▼
2. ACTION CREATION
   ├─ Watcher creates FILE_*.md
   ├─ Moves to /Needs_Action
   └─ Logs "file_drop" event
        │
        ▼
3. ORCHESTRATION
   ├─ Orchestrator detects new task
   ├─ Calls Claude: /process-inbox
   └─ Waits for completion
        │
        ▼
4. REASONING
   ├─ Claude reads task
   ├─ Checks Company_Handbook.md
   ├─ Analyzes content
   └─ Makes decision
        │
        ├─ If routine
        │  └─ CREATE_PLAN() → /Plans
        │
        └─ If sensitive
           └─ REQUEST_APPROVAL() → /Pending_Approval
        │
        ▼
5. APPROVAL (If Needed)
   ├─ Approval file created
   ├─ Human reviews
   ├─ Human moves to /Approved or /Rejected
   └─ Logs approval action
        │
        ▼
6. EXECUTION
   ├─ Orchestrator detects /Approved
   ├─ Executes approved action
   ├─ Logs result to /Logs
   └─ Moves to /Done
        │
        ▼
7. STATUS UPDATE
   ├─ Claude runs /update-dashboard
   ├─ Counts tasks in all folders
   ├─ Extracts recent activity
   └─ Updates Dashboard.md
```

---

## File Organization

### Vault Structure

```
AI_Employee_Vault/
│
├── Dashboard.md
│   └─ Real-time command center
│
├── Company_Handbook.md
│   └─ Rules and guidelines
│
├── Approved_Contacts.md
│   └─ Known contacts reference
│
├── Business_Goals.md
│   └─ Objectives and metrics
│
├── Drop/
│   └─ File drop zone (watched)
│
├── Inbox/
│   └─ Raw incoming items
│
├── Needs_Action/
│   ├─ EMAIL_*.md (from watchers)
│   ├─ FILE_*.md (from watchers)
│   └─ WHATSAPP_*.md (future)
│
├── Plans/
│   ├─ PLAN_*.md (created by Claude)
│   └─ Contains task analysis and steps
│
├── Pending_Approval/
│   ├─ APPROVAL_*.md (payment, email, etc)
│   └─ Awaiting human decision
│
├── Approved/
│   ├─ APPROVAL_*.md (moved here by human)
│   └─ Ready for execution
│
├── Rejected/
│   ├─ APPROVAL_*.md (rejected by human)
│   └─ Not to be executed
│
├── Done/
│   ├─ Completed files
│   └─ Archived for reference
│
└── Logs/
    ├─ YYYY-MM-DD.json
    └─ Audit trail
```

---

## Decision Logic

### Payment Approval Rules

```
IF payment_amount < $50 AND known_vendor:
    AUTO_APPROVE()
ELIF payment_amount < $50 AND unknown_vendor:
    REQUEST_APPROVAL()
ELIF payment_amount >= $50:
    REQUEST_APPROVAL()
ELIF new_recipient:
    REQUEST_APPROVAL()
```

### Email Processing Rules

```
IF contains ["legal", "contract", "confidential"]:
    FLAG_IMMEDIATE()
ELIF from_unknown_sender:
    REQUEST_APPROVAL()
ELIF from_known_contact:
    CAN_DRAFT_REPLY()
ELIF bulk_email:
    NEVER_REPLY()
```

### Task Processing Rules

```
IF task_marked_urgent:
    PRIORITY = HIGH
    ESCALATE_IMMEDIATELY()
ELIF contains_sensitive_keyword:
    PRIORITY = HIGH
    REQUEST_APPROVAL()
ELIF from_known_contact:
    PRIORITY = NORMAL
    CREATE_PLAN()
ELSE:
    PRIORITY = LOW
    QUEUE()
```

---

## Security Architecture

### Credential Management

```
Credentials
├─ Environment Variables (.env)
├─ OS Credential Manager
└─ ❌ NEVER in vault
```

### Approval Workflow

```
Action
├─ Low-risk
│  └─ Auto-execute
│
├─ Medium-risk
│  ├─ Create approval file
│  ├─ Wait for human
│  └─ Execute if approved
│
└─ High-risk
   ├─ Immediate escalation
   ├─ Manual review required
   └─ No auto-execution
```

### Audit Logging

```
Every Action
├─ Timestamp
├─ Actor (Claude)
├─ Action Type (email, payment, etc.)
├─ Target (recipient, amount, etc.)
├─ Approval Status
└─ Result (success/failure)
```

---

## Process Management

### Watcher Lifecycle

```
START
  ├─ Initialize connection
  ├─ Create vault directories
  └─ Load previous state
       │
       ▼
MONITORING
  ├─ Check for updates (every 30-120s)
  ├─ Create action files
  └─ Log events
       │
       ├─ On Error
       │  └─ Retry with backoff
       │
       └─ On Shutdown
          └─ Cleanup gracefully
```

### Orchestrator Lifecycle

```
START
  ├─ Load configuration
  ├─ Create vault directories
  └─ Initialize log files
       │
       ▼
MONITORING
  ├─ Check /Needs_Action for tasks
  │  └─ Trigger Claude
  │
  ├─ Check /Approved for actions
  │  └─ Execute action
  │
  └─ Periodically update Dashboard
       │
       └─ Log everything
```

---

## Integration Points

### Claude Code Integration

**Input:**
- Reads: `/Needs_Action/*.md`, `Company_Handbook.md`
- Trigger: `/process-inbox` command

**Output:**
- Creates: `/Plans/*.md`, `/Pending_Approval/*.md`
- Updates: `Dashboard.md`, `Logs/*.json`
- Moves: Files to `/Done`

### API Integration Points (Future)

Bronze tier does NOT include these, but prepared for:
- Email API (Gmail MCP)
- Payment API (Stripe/PayPal MCP)
- Social Media API (LinkedIn MCP)

---

## Error Handling

### Retry Strategy

```
Transient Error (timeout, rate limit)
  ├─ Retry with exponential backoff
  ├─ Max 3 attempts
  └─ Log each attempt

Authentication Error (expired token)
  ├─ Alert human
  ├─ Pause operations
  └─ Require manual intervention

Logic Error (Claude misinterprets)
  ├─ Create review queue
  ├─ Flag for human
  └─ Don't execute
```

### Graceful Degradation

```
If Gmail down:
  └─ Continue with filesystem watcher

If Claude unavailable:
  └─ Queue tasks, don't process

If Obsidian vault locked:
  └─ Write to temp, sync when available
```

---

## Performance Characteristics

| Metric | Value | Notes |
|--------|-------|-------|
| Task Detection Latency | 30-120 seconds | Depends on watcher interval |
| Claude Processing Time | 10-30 seconds | Depends on task complexity |
| Approval Turnaround | Manual | Depends on human |
| System Memory | < 100 MB | Lightweight Python processes |
| Disk I/O | Minimal | Only vault writes |
| CPU Usage | < 5% idle | Active only during processing |

---

## Scaling Considerations

### Bronze Tier Limits

- **Max Tasks/Day:** ~100 (manual approval)
- **Max Watchers:** 2-3 (filesystem + Gmail)
- **Max Concurrent Processes:** 5 (orchestrator + watchers + Claude)

### Path to Silver (Multi-Watcher)

```
Bronze (1-2 watchers)
  └─ Add more watchers
     ├─ WhatsApp watcher
     ├─ LinkedIn watcher
     └─ Calendar watcher

Silver (3+ watchers)
  ├─ Coordinator handles conflicts
  ├─ Task deduplication
  └─ Priority-based processing
```

---

## Dependencies

### External

- Python 3.8+
- Claude Code (installed via npm)
- Google APIs (optional, for Gmail)

### Internal

- pathlib (file handling)
- logging (audit trail)
- json (structured data)
- yaml (configuration)

---

## Testing Strategy

### Unit Tests
- Watcher file detection
- Plan creation logic
- Approval workflow

### Integration Tests
- End-to-end task processing
- File movement between folders
- Log entry creation

### Manual Tests
- File drop → Action creation
- Claude processing → Plan creation
- Approval workflow → Execution

---

## Future Enhancements

### Silver Tier
- Multiple active watchers
- MCP-based external integrations
- Scheduling system (cron)
- LinkedIn auto-posting

### Gold Tier
- Odoo accounting integration
- Multi-channel social media
- CEO briefing generation
- Cloud deployment

---

## Conclusion

The Bronze tier provides a solid foundation for autonomous task processing with strong security controls and audit logging. It's designed to be extended to Silver and Gold tiers as needed.

**Key Design Principles:**
- ✅ Local-first (privacy)
- ✅ Human-in-the-loop (safety)
- ✅ Audit logging (accountability)
- ✅ Simple to extend (modularity)

---

**Architecture Review Date:** 2026-03-19
