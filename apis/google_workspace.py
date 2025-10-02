"""
Google Workspace Integration
============================

Unified interface for Google Workspace APIs including Gmail, Drive, Docs, Sheets, and Calendar.
This module wraps the modular clients from the src package for easy orchestration.
"""

import os
import sys
from typing import List, Optional, Dict, Any

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.auth.authenticator import GoogleAuthenticator
from src.gmail.client import GmailClient
from src.drive.client import DriveClient
from src.docs.client import DocsClient
from src.sheets.client import SheetsClient
from src.calendar.client import CalendarClient


class GoogleWorkspaceIntegration:
    """
    Unified Google Workspace integration for AI orchestration.
    
    Provides easy access to Gmail, Drive, Docs, Sheets, and Calendar APIs
    with automatic authentication handling.
    """
    
    def __init__(
        self,
        credentials_file: str = 'credentials.json',
        token_file: str = 'token.json'
    ):
        """
        Initialize Google Workspace integration.
        
        Args:
            credentials_file: Path to OAuth credentials JSON
            token_file: Path to store access token
        """
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.authenticator = GoogleAuthenticator(credentials_file, token_file)
        self.credentials = None
        
        # Client instances (lazy loaded)
        self._gmail_client = None
        self._drive_client = None
        self._docs_client = None
        self._sheets_client = None
        self._calendar_client = None
    
    def authenticate(self, services: Optional[List[str]] = None) -> bool:
        """
        Authenticate with Google Workspace APIs.
        
        Args:
            services: List of services to authenticate for.
                     If None, authenticates for all services.
        
        Returns:
            True if authentication successful
        """
        if services is None:
            services = ['gmail', 'drive', 'docs', 'sheets', 'calendar']
        
        try:
            self.credentials = self.authenticator.get_credentials(services)
            print("✅ Authentication successful!")
            return True
        except Exception as e:
            print(f"❌ Authentication failed: {e}")
            return False
    
    @property
    def gmail(self) -> GmailClient:
        """Get Gmail client instance."""
        if self._gmail_client is None:
            if self.credentials is None:
                self.authenticate(['gmail'])
            self._gmail_client = GmailClient(self.credentials)
        return self._gmail_client
    
    @property
    def drive(self) -> DriveClient:
        """Get Drive client instance."""
        if self._drive_client is None:
            if self.credentials is None:
                self.authenticate(['drive'])
            self._drive_client = DriveClient(self.credentials)
        return self._drive_client
    
    @property
    def docs(self) -> DocsClient:
        """Get Docs client instance."""
        if self._docs_client is None:
            if self.credentials is None:
                self.authenticate(['docs'])
            self._docs_client = DocsClient(self.credentials)
        return self._docs_client
    
    @property
    def sheets(self) -> SheetsClient:
        """Get Sheets client instance."""
        if self._sheets_client is None:
            if self.credentials is None:
                self.authenticate(['sheets'])
            self._sheets_client = SheetsClient(self.credentials)
        return self._sheets_client
    
    @property
    def calendar(self) -> CalendarClient:
        """Get Calendar client instance."""
        if self._calendar_client is None:
            if self.credentials is None:
                self.authenticate(['calendar'])
            self._calendar_client = CalendarClient(self.credentials)
        return self._calendar_client
    
    # Legacy compatibility methods for existing scripts
    
    def get_service(self, service_name: str, version: str):
        """
        Get a Google API service (legacy compatibility).
        
        Args:
            service_name: Name of the service (e.g., 'sheets', 'docs')
            version: API version (e.g., 'v4', 'v1')
        
        Returns:
            Google API service object
        """
        from googleapiclient.discovery import build
        
        if self.credentials is None:
            # Map service names to authentication scopes
            service_map = {
                'sheets': ['sheets'],
                'docs': ['docs'],
                'drive': ['drive'],
                'gmail': ['gmail'],
                'calendar': ['calendar']
            }
            self.authenticate(service_map.get(service_name, [service_name]))
        
        return build(service_name, version, credentials=self.credentials)
    
    def create_document(self, title: str) -> Dict[str, Any]:
        """
        Create a new Google Doc.
        
        Args:
            title: Document title
        
        Returns:
            Created document metadata
        """
        return self.docs.create_document(title)
    
    def create_spreadsheet(self, title: str, sheet_names: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Create a new Google Sheet.
        
        Args:
            title: Spreadsheet title
            sheet_names: List of sheet names to create
        
        Returns:
            Created spreadsheet metadata
        """
        return self.sheets.create_spreadsheet(title, sheet_names)
    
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
        Send an email via Gmail.
        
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
        return self.gmail.send_email(to, subject, body, cc, bcc, attachments, html)
    
    def create_folder(self, folder_name: str, parent_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Create a folder in Google Drive.
        
        Args:
            folder_name: Name of the folder
            parent_id: Parent folder ID (optional)
        
        Returns:
            Created folder metadata
        """
        return self.drive.create_folder(folder_name, parent_id)
    
    def upload_file(
        self,
        file_path: str,
        folder_id: Optional[str] = None,
        file_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Upload a file to Google Drive.
        
        Args:
            file_path: Local path to the file
            folder_id: Parent folder ID (optional)
            file_name: Name for the file in Drive
        
        Returns:
            Uploaded file metadata
        """
        return self.drive.upload_file(file_path, folder_id, file_name)
    
    def list_files(self, query: str = '', max_results: int = 10) -> List[Dict[str, Any]]:
        """
        List files in Google Drive.
        
        Args:
            query: Search query
            max_results: Maximum number of files to return
        
        Returns:
            List of file metadata
        """
        return self.drive.list_files(query, max_results)
    
    def read_sheet_values(self, spreadsheet_id: str, range_name: str) -> List[List[Any]]:
        """
        Read values from a Google Sheet.
        
        Args:
            spreadsheet_id: The spreadsheet ID
            range_name: Range in A1 notation
        
        Returns:
            2D list of cell values
        """
        return self.sheets.read_values(spreadsheet_id, range_name)
    
    def write_sheet_values(
        self,
        spreadsheet_id: str,
        range_name: str,
        values: List[List[Any]]
    ) -> Dict[str, Any]:
        """
        Write values to a Google Sheet.
        
        Args:
            spreadsheet_id: The spreadsheet ID
            range_name: Range in A1 notation
            values: 2D list of values to write
        
        Returns:
            Update response metadata
        """
        return self.sheets.write_values(spreadsheet_id, range_name, values)
    
    def append_to_doc(self, document_id: str, text: str) -> Dict[str, Any]:
        """
        Append text to a Google Doc.
        
        Args:
            document_id: The document ID
            text: Text to append
        
        Returns:
            Update response
        """
        return self.docs.append_text(document_id, text)
    
    def create_calendar_event(
        self,
        summary: str,
        start_time: str,
        end_time: str,
        description: Optional[str] = None,
        location: Optional[str] = None,
        attendees: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Create a calendar event.
        
        Args:
            summary: Event title
            start_time: Start time (ISO format)
            end_time: End time (ISO format)
            description: Event description
            location: Event location
            attendees: List of attendee emails
        
        Returns:
            Created event metadata
        """
        return self.calendar.create_event(
            summary, start_time, end_time, description, location, attendees
        )


# Convenience function for quick initialization
def get_google_workspace(
    credentials_file: str = 'credentials.json',
    token_file: str = 'token.json'
) -> GoogleWorkspaceIntegration:
    """
    Quick initialization of Google Workspace integration.
    
    Args:
        credentials_file: Path to OAuth credentials JSON
        token_file: Path to store access token
    
    Returns:
        Initialized GoogleWorkspaceIntegration instance
    """
    gw = GoogleWorkspaceIntegration(credentials_file, token_file)
    gw.authenticate()
    return gw
