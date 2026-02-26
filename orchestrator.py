"""
Orchestrator - Master process for the AI Employee system.
Coordinates watchers, triggers Claude, and manages the approval workflow.
"""

import os
import json
import time
import subprocess
import logging
from pathlib import Path
from datetime import datetime
from typing import Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - [ORCHESTRATOR] - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('orchestrator.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class Orchestrator:
    """Master orchestrator for AI Employee system."""

    def __init__(self, vault_path: str = './AI_Employee_Vault'):
        """
        Initialize orchestrator.

        Args:
            vault_path: Path to AI_Employee_Vault
        """
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.plans = self.vault_path / 'Plans'
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.approved = self.vault_path / 'Approved'
        self.done = self.vault_path / 'Done'
        self.logs = self.vault_path / 'Logs'

        # Create directories if they don't exist
        for folder in [self.needs_action, self.plans, self.pending_approval, self.approved, self.done, self.logs]:
            folder.mkdir(parents=True, exist_ok=True)

        logger.info(f'Orchestrator initialized with vault: {self.vault_path}')

    def check_for_new_tasks(self) -> list:
        """Check for new tasks in Needs_Action folder."""
        try:
            tasks = []
            if self.needs_action.exists():
                for file in self.needs_action.glob('*.md'):
                    tasks.append(file)
            return sorted(tasks, key=lambda x: x.stat().st_mtime)[:5]  # Process up to 5 at a time
        except Exception as e:
            logger.error(f'Error checking for new tasks: {e}')
            return []

    def check_for_approved_actions(self) -> list:
        """Check for approved actions waiting to be executed."""
        try:
            actions = []
            if self.approved.exists():
                for file in self.approved.glob('*.md'):
                    actions.append(file)
            return sorted(actions, key=lambda x: x.stat().st_mtime)
        except Exception as e:
            logger.error(f'Error checking for approved actions: {e}')
            return []

    def trigger_claude_for_task(self, task_file: Path) -> bool:
        """
        Trigger Claude Code to process a task.

        Args:
            task_file: Path to task file in Needs_Action

        Returns:
            True if Claude was triggered successfully
        """
        try:
            # Read task file
            task_content = task_file.read_text(encoding='utf-8')
            task_name = task_file.stem

            logger.info(f'Triggering Claude for task: {task_name}')

            # Create a prompt for Claude
            prompt = f'''
## New Task in Inbox

File: {task_file.name}

Content:
{task_content}

---

Please process this task:
1. Read and understand the task
2. If you need to take action, check Company_Handbook.md for rules
3. Create a Plan in /Plans folder with detailed steps
4. For sensitive actions, create an approval request in /Pending_Approval
5. Log your actions in /Logs

After you're done, let me know what you completed.
'''

            # Option 1: Use Claude Code CLI (if available)
            # This requires claude CLI to be installed and configured
            try:
                result = subprocess.run(
                    ['claude', 'chat'],
                    input=prompt.encode('utf-8'),
                    capture_output=True,
                    timeout=30,
                    text=False
                )

                if result.returncode == 0:
                    logger.info(f'Claude processed task: {task_name}')
                    # Move task to done
                    self.move_file(task_file, self.done)
                    return True
                else:
                    logger.warning(f'Claude returned error for {task_name}')
                    return False

            except FileNotFoundError:
                logger.warning('Claude CLI not found. Please install claude-code.')
                logger.info('Manual instruction: Run "claude" in your terminal and paste the task content.')
                return False
            except subprocess.TimeoutExpired:
                logger.warning('Claude processing timeout')
                return False

        except Exception as e:
            logger.error(f'Error triggering Claude: {e}')
            return False

    def execute_approved_action(self, action_file: Path) -> bool:
        """
        Execute an approved action.

        Args:
            action_file: Path to approved action file

        Returns:
            True if action was executed
        """
        try:
            action_content = action_file.read_text(encoding='utf-8')
            action_name = action_file.stem

            # Parse frontmatter
            action_type = self._extract_frontmatter(action_content, 'action')

            logger.info(f'Executing approved action: {action_type}')

            # Log the action
            self.log_action(action_type, action_name, 'executed')

            # Move file to done
            self.move_file(action_file, self.done)

            return True

        except Exception as e:
            logger.error(f'Error executing approved action: {e}')
            return False

    def update_dashboard(self):
        """Update Dashboard.md with current statistics."""
        try:
            needs_action_count = len(list(self.needs_action.glob('*.md')))
            pending_approval_count = len(list(self.pending_approval.glob('*.md')))
            done_count = len(list(self.done.glob('*.md')))

            dashboard_path = self.vault_path / 'Dashboard.md'
            dashboard_content = dashboard_path.read_text(encoding='utf-8')

            # Update counts (simple string replacement for Bronze tier)
            updated_content = dashboard_content.replace(
                '- **Pending Tasks:** 0',
                f'- **Pending Tasks:** {needs_action_count}'
            ).replace(
                '- **Pending Approvals:** 0',
                f'- **Pending Approvals:** {pending_approval_count}'
            ).replace(
                '- **Completed Today:** 0',
                f'- **Completed Today:** {done_count}'
            ).replace(
                '**Last Updated:**',
                f'**Last Updated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}'
            )

            dashboard_path.write_text(updated_content, encoding='utf-8')
            logger.info('Dashboard updated')

        except Exception as e:
            logger.error(f'Error updating dashboard: {e}')

    def move_file(self, source: Path, destination_dir: Path):
        """Move a file to a destination folder."""
        try:
            destination_dir.mkdir(parents=True, exist_ok=True)
            destination = destination_dir / source.name
            source.rename(destination)
            logger.info(f'Moved {source.name} to {destination_dir.name}')
        except Exception as e:
            logger.error(f'Error moving file: {e}')

    def log_action(self, action_type: str, description: str, status: str = 'success'):
        """Log an action to the logs folder."""
        try:
            log_file = self.logs / f'{datetime.now().strftime("%Y-%m-%d")}.json'

            log_entry = {
                'timestamp': datetime.now().isoformat(),
                'action_type': action_type,
                'description': description,
                'status': status
            }

            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry) + '\n')

        except Exception as e:
            logger.error(f'Failed to log action: {e}')

    @staticmethod
    def _extract_frontmatter(content: str, key: str) -> Optional[str]:
        """Extract value from YAML frontmatter."""
        try:
            lines = content.split('\n')
            if lines[0].strip() == '---':
                for line in lines[1:]:
                    if line.strip() == '---':
                        break
                    if line.startswith(f'{key}:'):
                        return line.split(':', 1)[1].strip()
        except Exception:
            pass
        return None

    def run(self, check_interval: int = 60):
        """
        Main orchestrator loop.

        Args:
            check_interval: Seconds between checks
        """
        logger.info(f'Orchestrator starting (check interval: {check_interval}s)')

        iteration = 0
        while True:
            try:
                iteration += 1

                # Check for new tasks
                tasks = self.check_for_new_tasks()
                if tasks:
                    logger.info(f'Found {len(tasks)} new task(s)')
                    for task in tasks[:1]:  # Process one at a time
                        self.trigger_claude_for_task(task)

                # Check for approved actions
                approved_actions = self.check_for_approved_actions()
                if approved_actions:
                    logger.info(f'Found {len(approved_actions)} approved action(s)')
                    for action in approved_actions:
                        self.execute_approved_action(action)

                # Update dashboard periodically
                if iteration % 5 == 0:
                    self.update_dashboard()

                time.sleep(check_interval)

            except KeyboardInterrupt:
                logger.info('Orchestrator interrupted by user')
                break
            except Exception as e:
                logger.error(f'Error in orchestrator loop: {e}')
                time.sleep(check_interval)


def main():
    """Main entry point."""
    import sys

    vault_path = sys.argv[1] if len(sys.argv) > 1 else './AI_Employee_Vault'
    check_interval = int(sys.argv[2]) if len(sys.argv) > 2 else 60

    orchestrator = Orchestrator(vault_path)
    orchestrator.run(check_interval)


if __name__ == '__main__':
    main()
