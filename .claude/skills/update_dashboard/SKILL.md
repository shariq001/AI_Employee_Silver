# Update Dashboard Agent Skill

Update the AI Employee dashboard with current system status.

## Capability

When invoked, this skill:
1. Reads task counts from all status folders
2. Scans recent activity in logs
3. Calculates performance metrics
4. Updates `AI_Employee_Vault/Dashboard.md` with live data

## Usage

```
/update-dashboard
```

## What happens

- Counts tasks in each folder (Needs_Action, Plans, Pending_Approval, Done, etc.)
- Summarizes recent activity
- Updates performance metrics
- Refreshes dashboard timestamps
- Ensures Dashboard.md reflects current system state
