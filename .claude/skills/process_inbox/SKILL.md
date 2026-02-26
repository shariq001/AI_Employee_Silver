# Process Inbox Agent Skill

Process tasks from the `Needs_Action` folder and create plans.

## Capability

When invoked, this skill:
1. Reads all `.md` files from `AI_Employee_Vault/Needs_Action/`
2. Analyzes each task against rules in `AI_Employee_Vault/Company_Handbook.md`
3. Creates a plan for each task in `AI_Employee_Vault/Plans/`
4. Determines if approval is needed and creates approval requests in `AI_Employee_Vault/Pending_Approval/` if necessary
5. Updates the dashboard with task status

## Usage

```
/process-inbox
```

## What happens

- Claude reads incoming tasks
- Creates execution plans in `/Plans/`
- Requests approval for sensitive actions in `/Pending_Approval/`
- Logs all actions to `/Logs/`
- Updates `Dashboard.md` with current status
