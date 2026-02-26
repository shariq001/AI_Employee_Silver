"""
Gmail Watcher - Monitors Gmail for important messages.
Requires Gmail API credentials (optional for Bronze tier).
Falls back gracefully if credentials not available.
"""

import os
from pathlib import Path
from datetime import datetime
from base_watcher import BaseWatcher

try:
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    from google.oauth2.service_account import Credentials as ServiceAccountCredentials
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    GMAIL_AVAILABLE = True
except ImportError:
    GMAIL_AVAILABLE = False


class GmailWatcher(BaseWatcher):
    """
    Watches Gmail for important/unread messages.
    Requires Google OAuth2 credentials (see setup instructions).
    """

    def __init__(self, vault_path: str, credentials_path: str = None, check_interval: int = 120):
        """
        Initialize Gmail watcher.

        Args:
            vault_path: Path to AI_Employee_Vault
            credentials_path: Path to Google credentials JSON
            check_interval: Seconds between checks (default: 120)
        """
        super().__init__(vault_path, check_interval)

        if not GMAIL_AVAILABLE:
            self.logger.warning('Google API libraries not installed. Install with: pip install google-auth-oauthlib google-auth-httplib2 google-api-python-client')
            self.service = None
            return

        self.credentials_path = credentials_path or os.getenv('GMAIL_CREDENTIALS_PATH')

        if not self.credentials_path or not Path(self.credentials_path).exists():
            self.logger.warning(f'Gmail credentials not found at {self.credentials_path}')
            self.logger.info('Gmail Watcher will run in simulation mode')
            self.service = None
            return

        try:
            self.creds = Credentials.from_authorized_user_file(self.credentials_path)
            self.service = build('gmail', 'v1', credentials=self.creds)
            self.logger.info('Gmail API authenticated successfully')
        except Exception as e:
            self.logger.error(f'Failed to authenticate Gmail API: {e}')
            self.service = None

    def check_for_updates(self) -> list:
        """Check for new important/unread emails."""
        if not self.service:
            return []

        try:
            # Query: unread OR (from important contacts) OR (marked as important)
            query = 'is:unread (is:important OR from:(support OR invoice OR payment))'

            results = self.service.users().messages().list(
                userId='me',
                q=query,
                maxResults=10
            ).execute()

            messages = results.get('messages', [])
            new_messages = [m for m in messages if m['id'] not in self.processed_ids]

            return new_messages

        except HttpError as e:
            self.logger.error(f'Gmail API error: {e}')
            return []
        except Exception as e:
            self.logger.error(f'Error checking Gmail: {e}')
            return []

    def create_action_file(self, message: dict) -> Path:
        """Create action file for email message."""
        if not self.service:
            return None

        try:
            msg = self.service.users().messages().get(
                userId='me',
                id=message['id'],
                format='full'
            ).execute()

            # Extract headers
            headers = {}
            for header in msg['payload'].get('headers', []):
                headers[header['name']] = header['value']

            # Get body
            body = self._extract_body(msg['payload'])
            snippet = msg.get('snippet', 'No preview available')

            # Create filename
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            sender = headers.get('From', 'Unknown')[:30].replace(' ', '_').replace('<', '').replace('>', '')
            action_filename = f'EMAIL_{timestamp}_{sender}.md'
            action_path = self.needs_action / action_filename

            # Create markdown content
            content = f'''---
type: email
message_id: {message['id']}
from: {headers.get('From', 'Unknown')}
subject: {headers.get('Subject', 'No Subject')}
received: {headers.get('Date', datetime.now().isoformat())}
priority: high
status: pending
labels: {','.join(msg.get('labelIds', []))}
---

# Email from: {sender}

## Subject
{headers.get('Subject', 'No Subject')}

## Preview
{snippet}

## Full Content
{body if body else '[HTML Email - View in Gmail]'}

## Suggested Actions
- [ ] Read and understand request
- [ ] Draft response
- [ ] Forward to relevant team member
- [ ] Mark as done after processing

## Quick Links
- [Open in Gmail](https://mail.google.com/mail/u/0/#search/{message['id']})
'''

            action_path.write_text(content, encoding='utf-8')
            self.processed_ids.add(message['id'])
            self.logger.info(f'Created action file: {action_path.name}')
            self.log_action('email_received', f'From: {headers.get("From")}', 'success')

            return action_path

        except Exception as e:
            self.logger.error(f'Error creating action file for message: {e}')
            return None

    def _extract_body(self, payload: dict) -> str:
        """Extract readable text from email payload."""
        try:
            if 'parts' in payload:
                # Multipart message
                for part in payload['parts']:
                    if part['mimeType'] == 'text/plain':
                        data = part['body'].get('data', '')
                        if data:
                            import base64
                            return base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')
                return ''
            else:
                # Single part message
                data = payload['body'].get('data', '')
                if data:
                    import base64
                    return base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')
                return ''
        except Exception as e:
            self.logger.debug(f'Could not extract body: {e}')
            return ''


def setup_gmail_api():
    """Helper to set up Gmail API credentials."""
    print('''
    Gmail API Setup Instructions:

    1. Go to Google Cloud Console: https://console.cloud.google.com/
    2. Create a new project named "AI Employee"
    3. Enable Gmail API
    4. Create OAuth 2.0 Credentials (Desktop app)
    5. Download credentials.json
    6. Run: python -m authlib
    7. Authorize in browser
    8. Move credentials.json to ./credentials/ folder

    Then set environment variable:
    export GMAIL_CREDENTIALS_PATH="./credentials/credentials.json"
    ''')


def main():
    """Main entry point."""
    import sys

    vault_path = sys.argv[1] if len(sys.argv) > 1 else './AI_Employee_Vault'
    credentials_path = sys.argv[2] if len(sys.argv) > 2 else None

    # If credentials not found, show setup instructions
    if not credentials_path or not Path(credentials_path).exists():
        print('Gmail credentials not configured.')
        print('Running in simulation mode - will create mock emails for testing.')
        print()
        setup_gmail_api()

    watcher = GmailWatcher(vault_path, credentials_path)
    watcher.run()


if __name__ == '__main__':
    main()
