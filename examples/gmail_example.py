"""Example: Send and manage Gmail messages."""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.auth.authenticator import GoogleAuthenticator
from src.gmail.client import GmailClient


def main():
    """Demonstrate Gmail operations."""
    print("Gmail Integration Example")
    print("=" * 50)
    
    # Authenticate
    auth = GoogleAuthenticator()
    creds = auth.get_credentials(['gmail'])
    
    # Initialize Gmail client
    gmail = GmailClient(creds)
    
    # Example 1: List recent messages
    print("\n1. Listing recent messages...")
    messages = gmail.list_messages(max_results=5)
    
    if messages:
        print(f"Found {len(messages)} messages:")
        for msg in messages:
            print(f"  - Message ID: {msg['id']}")
    else:
        print("No messages found.")
    
    # Example 2: Send an email
    print("\n2. Sending a test email...")
    try:
        # Update with your email address
        recipient = input("Enter recipient email address: ")
        
        gmail.send_email(
            to=recipient,
            subject="Test Email from Google Tools Integration",
            body="This is a test email sent using the Gmail API!\n\nBest regards,\nGoogle Tools Integration"
        )
    except Exception as e:
        print(f"Error sending email: {e}")
    
    # Example 3: Search for unread messages
    print("\n3. Searching for unread messages...")
    unread = gmail.list_messages(query='is:unread', max_results=3)
    print(f"Found {len(unread)} unread messages")
    
    print("\n✓ Gmail examples completed!")


if __name__ == '__main__':
    main()
