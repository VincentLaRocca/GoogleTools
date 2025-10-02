"""Google OAuth 2.0 authentication handler."""

import os
import pickle
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from typing import List, Optional


class GoogleAuthenticator:
    """Handles OAuth 2.0 authentication for Google APIs."""
    
    # Common scopes for Google APIs
    SCOPES = {
        'gmail': 'https://www.googleapis.com/auth/gmail.modify',
        'drive': 'https://www.googleapis.com/auth/drive',
        'calendar': 'https://www.googleapis.com/auth/calendar',
        'sheets': 'https://www.googleapis.com/auth/spreadsheets',
        'docs': 'https://www.googleapis.com/auth/documents',
    }
    
    def __init__(self, credentials_file: str = 'credentials.json', token_file: str = 'token.json'):
        """
        Initialize the authenticator.
        
        Args:
            credentials_file: Path to the OAuth 2.0 credentials JSON file
            token_file: Path to store the access token
        """
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.creds: Optional[Credentials] = None
    
    def get_credentials(self, services: List[str]) -> Credentials:
        """
        Get valid credentials for the specified Google services.
        
        Args:
            services: List of service names (e.g., ['gmail', 'drive'])
        
        Returns:
            Valid Google OAuth 2.0 credentials
        
        Raises:
            FileNotFoundError: If credentials file is not found
            ValueError: If invalid service name is provided
        """
        # Build scopes list
        scopes = []
        for service in services:
            if service not in self.SCOPES:
                raise ValueError(f"Unknown service: {service}. Available: {list(self.SCOPES.keys())}")
            scopes.append(self.SCOPES[service])
        
        # Load existing token if available
        if os.path.exists(self.token_file):
            with open(self.token_file, 'rb') as token:
                self.creds = pickle.load(token)
        
        # Refresh or create new credentials if needed
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                print("Refreshing access token...")
                self.creds.refresh(Request())
            else:
                if not os.path.exists(self.credentials_file):
                    raise FileNotFoundError(
                        f"Credentials file '{self.credentials_file}' not found. "
                        "Please download it from Google Cloud Console."
                    )
                
                print("Starting OAuth 2.0 flow...")
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, scopes
                )
                self.creds = flow.run_local_server(port=0)
            
            # Save credentials for future use
            with open(self.token_file, 'wb') as token:
                pickle.dump(self.creds, token)
            print("Credentials saved successfully!")
        
        return self.creds
    
    def revoke_credentials(self) -> None:
        """Revoke and delete stored credentials."""
        if os.path.exists(self.token_file):
            os.remove(self.token_file)
            print("Credentials revoked and deleted.")
        else:
            print("No credentials to revoke.")
