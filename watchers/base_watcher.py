"""
Base Watcher - Template for all watchers in the AI Employee system.
All watchers inherit from BaseWatcher to ensure consistent behavior.
"""

import time
import logging
from pathlib import Path
from abc import ABC, abstractmethod
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('watchers.log'),
        logging.StreamHandler()
    ]
)


class BaseWatcher(ABC):
    """Abstract base class for all watchers."""

    def __init__(self, vault_path: str, check_interval: int = 60):
        """
        Initialize the watcher.

        Args:
            vault_path: Path to the AI_Employee_Vault
            check_interval: Seconds between checks (default: 60)
        """
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.check_interval = check_interval
        self.logger = logging.getLogger(self.__class__.__name__)
        self.processed_ids = set()

        # Ensure vault structure exists
        self.needs_action.mkdir(parents=True, exist_ok=True)
        self.logger.info(f'Watcher initialized: {self.__class__.__name__}')

    @abstractmethod
    def check_for_updates(self) -> list:
        """
        Check for new items to process.

        Returns:
            List of new items detected
        """
        pass

    @abstractmethod
    def create_action_file(self, item) -> Path:
        """
        Create a markdown file in Needs_Action folder.

        Args:
            item: Item to create action file for

        Returns:
            Path to created file
        """
        pass

    def run(self):
        """Main loop: continuously check for updates."""
        self.logger.info(f'Starting {self.__class__.__name__} loop')
        iteration = 0

        while True:
            try:
                iteration += 1
                items = self.check_for_updates()

                if items:
                    self.logger.info(f'Found {len(items)} new items')
                    for item in items:
                        self.create_action_file(item)
                else:
                    if iteration % 10 == 0:  # Log every 10 iterations to reduce noise
                        self.logger.debug(f'No new items (iteration {iteration})')

                time.sleep(self.check_interval)

            except KeyboardInterrupt:
                self.logger.info('Watcher interrupted by user')
                break
            except Exception as e:
                self.logger.error(f'Error in {self.__class__.__name__}: {e}', exc_info=True)
                # Don't crash - wait and retry
                time.sleep(self.check_interval)

    def log_action(self, action_type: str, description: str, status: str = 'success'):
        """Log an action to the logs folder."""
        logs_dir = self.vault_path / 'Logs'
        logs_dir.mkdir(exist_ok=True)

        log_file = logs_dir / f'{datetime.now().strftime("%Y-%m-%d")}.json'

        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'watcher': self.__class__.__name__,
            'action_type': action_type,
            'description': description,
            'status': status
        }

        # Simple JSON append (in production, use proper JSON library)
        import json
        try:
            with open(log_file, 'a') as f:
                f.write(json.dumps(log_entry) + '\n')
        except Exception as e:
            self.logger.error(f'Failed to log action: {e}')
