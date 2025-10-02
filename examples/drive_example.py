"""Example: Upload and manage Google Drive files."""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.auth.authenticator import GoogleAuthenticator
from src.drive.client import DriveClient


def main():
    """Demonstrate Google Drive operations."""
    print("Google Drive Integration Example")
    print("=" * 50)
    
    # Authenticate
    auth = GoogleAuthenticator()
    creds = auth.get_credentials(['drive'])
    
    # Initialize Drive client
    drive = DriveClient(creds)
    
    # Example 1: List files
    print("\n1. Listing recent files...")
    files = drive.list_files(max_results=5)
    
    if files:
        print(f"Found {len(files)} files:")
        for file in files:
            print(f"  - {file['name']} (ID: {file['id']})")
    else:
        print("No files found.")
    
    # Example 2: Create a folder
    print("\n2. Creating a test folder...")
    try:
        folder = drive.create_folder("Test Folder - Google Tools Integration")
        print(f"Folder URL: {folder['webViewLink']}")
    except Exception as e:
        print(f"Error creating folder: {e}")
    
    # Example 3: Search for specific files
    print("\n3. Searching for PDF files...")
    pdfs = drive.list_files(query="mimeType='application/pdf'", max_results=3)
    print(f"Found {len(pdfs)} PDF files")
    
    print("\n✓ Google Drive examples completed!")


if __name__ == '__main__':
    main()
