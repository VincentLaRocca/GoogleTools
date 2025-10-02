"""Gmail API client for sending and managing emails."""

import base64
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from typing import List, Optional, Dict, Any
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials


class GmailClient:
    """Client for interacting with Gmail API."""
    
    def __init__(self, credentials: Credentials):
        """
        Initialize Gmail client.
        
        Args:
            credentials: Valid Google OAuth 2.0 credentials
        """
        self.service = build('gmail', 'v1', credentials=credentials)
        self.user_id = 'me'
    
    def send_email(
        self,
        to: str,
        subject: str,
        body: str,
        cc: Optional[str] = None,
        bcc: Optional[str] = None,
        attachments: Optional[List[str]] = None,
        html: bool = False
    ) -> Dict[str, Any]:
        """
        Send an email.
        
        Args:
            to: Recipient email address
            subject: Email subject
            body: Email body content
            cc: CC recipients (comma-separated)
            bcc: BCC recipients (comma-separated)
            attachments: List of file paths to attach
            html: Whether body is HTML content
        
        Returns:
            API response with message details
        """
        message = MIMEMultipart() if attachments else MIMEText(body, 'html' if html else 'plain')
        
        if isinstance(message, MIMEMultipart):
            message.attach(MIMEText(body, 'html' if html else 'plain'))
        
        message['to'] = to
        message['subject'] = subject
        
        if cc:
            message['cc'] = cc
        if bcc:
            message['bcc'] = bcc
        
        # Add attachments
        if attachments:
            for filepath in attachments:
                with open(filepath, 'rb') as f:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(f.read())
                    encoders.encode_base64(part)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename={filepath.split("/")[-1]}'
                    )
                    message.attach(part)
        
        raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
        
        result = self.service.users().messages().send(
            userId=self.user_id,
            body={'raw': raw_message}
        ).execute()
        
        print(f"Email sent successfully! Message ID: {result['id']}")
        return result
    
    def list_messages(
        self,
        query: str = '',
        max_results: int = 10,
        label_ids: Optional[List[str]] = None
    ) -> List[Dict[str, Any]]:
        """
        List messages matching the query.
        
        Args:
            query: Gmail search query (e.g., 'is:unread', 'from:example@gmail.com')
            max_results: Maximum number of messages to return
            label_ids: Filter by label IDs (e.g., ['INBOX', 'UNREAD'])
        
        Returns:
            List of message metadata
        """
        results = self.service.users().messages().list(
            userId=self.user_id,
            q=query,
            maxResults=max_results,
            labelIds=label_ids
        ).execute()
        
        messages = results.get('messages', [])
        return messages
    
    def get_message(self, message_id: str) -> Dict[str, Any]:
        """
        Get full message details.
        
        Args:
            message_id: The message ID
        
        Returns:
            Full message data
        """
        message = self.service.users().messages().get(
            userId=self.user_id,
            id=message_id,
            format='full'
        ).execute()
        
        return message
    
    def delete_message(self, message_id: str) -> None:
        """
        Permanently delete a message.
        
        Args:
            message_id: The message ID to delete
        """
        self.service.users().messages().delete(
            userId=self.user_id,
            id=message_id
        ).execute()
        print(f"Message {message_id} deleted successfully!")
    
    def mark_as_read(self, message_id: str) -> Dict[str, Any]:
        """
        Mark a message as read.
        
        Args:
            message_id: The message ID
        
        Returns:
            Updated message data
        """
        return self.service.users().messages().modify(
            userId=self.user_id,
            id=message_id,
            body={'removeLabelIds': ['UNREAD']}
        ).execute()
    
    def mark_as_unread(self, message_id: str) -> Dict[str, Any]:
        """
        Mark a message as unread.
        
        Args:
            message_id: The message ID
        
        Returns:
            Updated message data
        """
        return self.service.users().messages().modify(
            userId=self.user_id,
            id=message_id,
            body={'addLabelIds': ['UNREAD']}
        ).execute()
