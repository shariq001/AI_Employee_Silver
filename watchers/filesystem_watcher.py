"""
File System Watcher - Monitors for file drops and desktop input.
This watcher creates action items when files are dropped into a monitored folder.
"""

import time
import shutil
from pathlib import Path
from datetime import datetime
from base_watcher import BaseWatcher


class FileSystemWatcher(BaseWatcher):
    """
    Watches a local folder (e.g., Desktop/AI_Employee_Drop) for file drops.
    Creates action items in Needs_Action when files appear.
    """

    def __init__(self, vault_path: str, monitor_folders: list = None, check_interval: int = 30):
        """
        Initialize file system watcher.

        Args:
            vault_path: Path to AI_Employee_Vault
            monitor_folders: List of folders to monitor (defaults to Drop folder)
            check_interval: Seconds between checks (default: 30)
        """
        super().__init__(vault_path, check_interval)

        if monitor_folders is None:
            # Default: monitor Drop folder in vault
            monitor_folders = [self.vault_path / 'Drop']

        self.monitor_folders = [Path(f) for f in monitor_folders]

        # Create monitor folders if they don't exist
        for folder in self.monitor_folders:
            folder.mkdir(parents=True, exist_ok=True)
            self.logger.info(f'Monitoring folder: {folder}')

        self.processed_files = set()

    def check_for_updates(self) -> list:
        """Check for new files in monitored folders."""
        new_files = []

        for folder in self.monitor_folders:
            if not folder.exists():
                continue

            try:
                for file_path in folder.iterdir():
                    if file_path.is_file():
                        file_key = f'{file_path.stat().st_mtime}:{file_path}'

                        if file_key not in self.processed_files:
                            new_files.append(file_path)
                            self.processed_files.add(file_key)
            except Exception as e:
                self.logger.error(f'Error scanning {folder}: {e}')

        return new_files

    def create_action_file(self, item: Path) -> Path:
        """Create action file for dropped file."""
        try:
            # Get file metadata
            file_size = item.stat().st_size
            file_name = item.name
            file_ext = item.suffix.lower()

            # Create action file in vault
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            action_filename = f'FILE_{timestamp}_{file_name}.md'
            action_path = self.needs_action / action_filename

            # Determine file type
            file_types = {
                '.pdf': 'PDF Document',
                '.txt': 'Text File',
                '.csv': 'Data File',
                '.jpg': 'Image',
                '.png': 'Image',
                '.doc': 'Document',
                '.docx': 'Document',
                '.xlsx': 'Spreadsheet',
                '.json': 'Data File',
            }

            file_type = file_types.get(file_ext, 'Unknown Document')

            # Create markdown metadata
            content = f'''---
type: file_drop
original_name: {file_name}
file_type: {file_type}
size_bytes: {file_size}
created_at: {datetime.now().isoformat()}
source_folder: {item.parent}
priority: normal
status: pending
---

# File Drop: {file_name}

A new file has been dropped for processing.

## File Details
- **Name:** {file_name}
- **Type:** {file_type}
- **Size:** {self._format_size(file_size)}
- **Received:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Suggested Actions
- [ ] Review file contents
- [ ] Categorize and file appropriately
- [ ] Archive after processing

## File Path
`{item.absolute()}`
'''

            # Write action file
            action_path.write_text(content, encoding='utf-8')
            self.logger.info(f'Created action file: {action_path.name}')
            self.log_action('file_drop', f'Dropped file: {file_name}', 'success')

            return action_path

        except Exception as e:
            self.logger.error(f'Error creating action file for {item}: {e}')
            return None

    @staticmethod
    def _format_size(bytes_size: int) -> str:
        """Format bytes to human-readable size."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes_size < 1024:
                return f'{bytes_size:.1f} {unit}'
            bytes_size /= 1024
        return f'{bytes_size:.1f} TB'


def main():
    """Main entry point."""
    import sys

    vault_path = sys.argv[1] if len(sys.argv) > 1 else './AI_Employee_Vault'
    monitor_folders = sys.argv[2:] if len(sys.argv) > 2 else None

    watcher = FileSystemWatcher(vault_path, monitor_folders)
    watcher.run()


if __name__ == '__main__':
    main()
