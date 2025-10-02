"""Google Sheets API client for spreadsheet operations."""

from typing import List, Optional, Dict, Any
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials


class SheetsClient:
    """Client for interacting with Google Sheets API."""
    
    def __init__(self, credentials: Credentials):
        """
        Initialize Sheets client.
        
        Args:
            credentials: Valid Google OAuth 2.0 credentials
        """
        self.service = build('sheets', 'v4', credentials=credentials)
    
    def create_spreadsheet(self, title: str, sheet_names: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Create a new spreadsheet.
        
        Args:
            title: Spreadsheet title
            sheet_names: List of sheet names to create
        
        Returns:
            Created spreadsheet metadata
        """
        spreadsheet = {
            'properties': {
                'title': title
            }
        }
        
        if sheet_names:
            spreadsheet['sheets'] = [
                {'properties': {'title': name}} for name in sheet_names
            ]
        
        result = self.service.spreadsheets().create(
            body=spreadsheet,
            fields='spreadsheetId,spreadsheetUrl'
        ).execute()
        
        print(f"Spreadsheet created! ID: {result['spreadsheetId']}")
        print(f"URL: {result['spreadsheetUrl']}")
        return result
    
    def read_values(
        self,
        spreadsheet_id: str,
        range_name: str
    ) -> List[List[Any]]:
        """
        Read values from a spreadsheet range.
        
        Args:
            spreadsheet_id: The spreadsheet ID
            range_name: Range in A1 notation (e.g., 'Sheet1!A1:D10')
        
        Returns:
            2D list of cell values
        """
        result = self.service.spreadsheets().values().get(
            spreadsheetId=spreadsheet_id,
            range=range_name
        ).execute()
        
        values = result.get('values', [])
        return values
    
    def write_values(
        self,
        spreadsheet_id: str,
        range_name: str,
        values: List[List[Any]],
        value_input_option: str = 'USER_ENTERED'
    ) -> Dict[str, Any]:
        """
        Write values to a spreadsheet range.
        
        Args:
            spreadsheet_id: The spreadsheet ID
            range_name: Range in A1 notation (e.g., 'Sheet1!A1')
            values: 2D list of values to write
            value_input_option: How to interpret input ('RAW' or 'USER_ENTERED')
        
        Returns:
            Update response metadata
        """
        body = {
            'values': values
        }
        
        result = self.service.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id,
            range=range_name,
            valueInputOption=value_input_option,
            body=body
        ).execute()
        
        print(f"{result.get('updatedCells')} cells updated!")
        return result
    
    def append_values(
        self,
        spreadsheet_id: str,
        range_name: str,
        values: List[List[Any]],
        value_input_option: str = 'USER_ENTERED'
    ) -> Dict[str, Any]:
        """
        Append values to a spreadsheet.
        
        Args:
            spreadsheet_id: The spreadsheet ID
            range_name: Range in A1 notation (e.g., 'Sheet1!A1')
            values: 2D list of values to append
            value_input_option: How to interpret input ('RAW' or 'USER_ENTERED')
        
        Returns:
            Append response metadata
        """
        body = {
            'values': values
        }
        
        result = self.service.spreadsheets().values().append(
            spreadsheetId=spreadsheet_id,
            range=range_name,
            valueInputOption=value_input_option,
            body=body
        ).execute()
        
        print(f"{result.get('updates').get('updatedCells')} cells appended!")
        return result
    
    def clear_values(self, spreadsheet_id: str, range_name: str) -> Dict[str, Any]:
        """
        Clear values from a spreadsheet range.
        
        Args:
            spreadsheet_id: The spreadsheet ID
            range_name: Range in A1 notation (e.g., 'Sheet1!A1:D10')
        
        Returns:
            Clear response metadata
        """
        result = self.service.spreadsheets().values().clear(
            spreadsheetId=spreadsheet_id,
            range=range_name
        ).execute()
        
        print(f"Range {range_name} cleared!")
        return result
    
    def batch_update(
        self,
        spreadsheet_id: str,
        requests: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Perform batch updates on a spreadsheet.
        
        Args:
            spreadsheet_id: The spreadsheet ID
            requests: List of update request objects
        
        Returns:
            Batch update response
        """
        body = {
            'requests': requests
        }
        
        result = self.service.spreadsheets().batchUpdate(
            spreadsheetId=spreadsheet_id,
            body=body
        ).execute()
        
        print(f"Batch update completed!")
        return result
