"""Google Docs API client for document operations."""

from typing import List, Optional, Dict, Any
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials


class DocsClient:
    """Client for interacting with Google Docs API."""
    
    def __init__(self, credentials: Credentials):
        """
        Initialize Docs client.
        
        Args:
            credentials: Valid Google OAuth 2.0 credentials
        """
        self.service = build('docs', 'v1', credentials=credentials)
    
    def create_document(self, title: str) -> Dict[str, Any]:
        """
        Create a new Google Doc.
        
        Args:
            title: Document title
        
        Returns:
            Created document metadata
        """
        document = {
            'title': title
        }
        
        result = self.service.documents().create(body=document).execute()
        
        print(f"Document created! ID: {result['documentId']}")
        print(f"Title: {result['title']}")
        return result
    
    def get_document(self, document_id: str) -> Dict[str, Any]:
        """
        Get document content and metadata.
        
        Args:
            document_id: The document ID
        
        Returns:
            Document data
        """
        document = self.service.documents().get(documentId=document_id).execute()
        return document
    
    def insert_text(
        self,
        document_id: str,
        text: str,
        index: int = 1
    ) -> Dict[str, Any]:
        """
        Insert text into a document.
        
        Args:
            document_id: The document ID
            text: Text to insert
            index: Position to insert text (1 = start of document)
        
        Returns:
            Update response
        """
        requests = [
            {
                'insertText': {
                    'location': {
                        'index': index
                    },
                    'text': text
                }
            }
        ]
        
        result = self.service.documents().batchUpdate(
            documentId=document_id,
            body={'requests': requests}
        ).execute()
        
        print(f"Text inserted at index {index}")
        return result
    
    def append_text(self, document_id: str, text: str) -> Dict[str, Any]:
        """
        Append text to the end of a document.
        
        Args:
            document_id: The document ID
            text: Text to append
        
        Returns:
            Update response
        """
        # Get current document to find end index
        doc = self.get_document(document_id)
        end_index = doc['body']['content'][-1]['endIndex'] - 1
        
        return self.insert_text(document_id, text, end_index)
    
    def batch_update(
        self,
        document_id: str,
        requests: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Perform batch updates on a document.
        
        Args:
            document_id: The document ID
            requests: List of update request objects
        
        Returns:
            Batch update response
        """
        result = self.service.documents().batchUpdate(
            documentId=document_id,
            body={'requests': requests}
        ).execute()
        
        print(f"Batch update completed!")
        return result
    
    def format_text(
        self,
        document_id: str,
        start_index: int,
        end_index: int,
        bold: Optional[bool] = None,
        italic: Optional[bool] = None,
        font_size: Optional[int] = None,
        foreground_color: Optional[Dict[str, float]] = None
    ) -> Dict[str, Any]:
        """
        Format text in a document.
        
        Args:
            document_id: The document ID
            start_index: Start position of text to format
            end_index: End position of text to format
            bold: Make text bold
            italic: Make text italic
            font_size: Font size in points
            foreground_color: RGB color dict (e.g., {'red': 1.0, 'green': 0.0, 'blue': 0.0})
        
        Returns:
            Update response
        """
        text_style = {}
        fields = []
        
        if bold is not None:
            text_style['bold'] = bold
            fields.append('bold')
        
        if italic is not None:
            text_style['italic'] = italic
            fields.append('italic')
        
        if font_size is not None:
            text_style['fontSize'] = {'magnitude': font_size, 'unit': 'PT'}
            fields.append('fontSize')
        
        if foreground_color is not None:
            text_style['foregroundColor'] = {'color': {'rgbColor': foreground_color}}
            fields.append('foregroundColor')
        
        requests = [
            {
                'updateTextStyle': {
                    'range': {
                        'startIndex': start_index,
                        'endIndex': end_index
                    },
                    'textStyle': text_style,
                    'fields': ','.join(fields)
                }
            }
        ]
        
        result = self.batch_update(document_id, requests)
        print(f"Text formatted from index {start_index} to {end_index}")
        return result
