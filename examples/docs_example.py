"""Example: Create and edit Google Docs."""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.auth.authenticator import GoogleAuthenticator
from src.docs.client import DocsClient


def main():
    """Demonstrate Google Docs operations."""
    print("Google Docs Integration Example")
    print("=" * 50)
    
    # Authenticate
    auth = GoogleAuthenticator()
    creds = auth.get_credentials(['docs'])
    
    # Initialize Docs client
    docs = DocsClient(creds)
    
    # Example 1: Create a new document
    print("\n1. Creating a new document...")
    try:
        document = docs.create_document("Test Document - Google Tools Integration")
        document_id = document['documentId']
        
        # Example 2: Add content to the document
        print("\n2. Adding content to the document...")
        
        # Add a title
        docs.insert_text(
            document_id=document_id,
            text="Google Tools Integration\n\n",
            index=1
        )
        
        # Format the title
        docs.format_text(
            document_id=document_id,
            start_index=1,
            end_index=27,
            bold=True,
            font_size=24
        )
        
        # Add body text
        docs.append_text(
            document_id=document_id,
            text="This is a test document created using the Google Docs API.\n\n"
        )
        
        docs.append_text(
            document_id=document_id,
            text="Features:\n"
        )
        
        # Format "Features:" as bold
        doc = docs.get_document(document_id)
        end_index = doc['body']['content'][-1]['endIndex']
        
        docs.format_text(
            document_id=document_id,
            start_index=end_index - 11,
            end_index=end_index - 1,
            bold=True
        )
        
        # Add bullet points
        docs.append_text(
            document_id=document_id,
            text="• Easy authentication\n• Simple API wrappers\n• Comprehensive examples\n"
        )
        
        print(f"\n✓ Document created and formatted!")
        print(f"Document ID: {document_id}")
        print(f"View at: https://docs.google.com/document/d/{document_id}/edit")
        
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n✓ Google Docs examples completed!")


if __name__ == '__main__':
    main()
