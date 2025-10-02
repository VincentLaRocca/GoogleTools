"""Example: Authenticate with Google APIs."""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.auth.authenticator import GoogleAuthenticator


def main():
    """Authenticate and save credentials."""
    print("Google Tools Integration - Authentication Example")
    print("=" * 50)
    
    # Initialize authenticator
    auth = GoogleAuthenticator()
    
    # Request access to multiple services
    services = ['gmail', 'drive', 'calendar', 'sheets', 'docs']
    
    print(f"\nRequesting access to: {', '.join(services)}")
    print("A browser window will open for authentication...\n")
    
    try:
        creds = auth.get_credentials(services)
        print("\n✓ Authentication successful!")
        print("You can now use all Google Tools Integration features.")
        
    except FileNotFoundError as e:
        print(f"\n✗ Error: {e}")
        print("\nPlease follow these steps:")
        print("1. Go to https://console.cloud.google.com/")
        print("2. Create a project and enable the required APIs")
        print("3. Create OAuth 2.0 credentials")
        print("4. Download the credentials JSON file")
        print("5. Save it as 'credentials.json' in the project root")
        
    except Exception as e:
        print(f"\n✗ Authentication failed: {e}")


if __name__ == '__main__':
    main()
