"""Example: Create and manage Google Sheets."""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.auth.authenticator import GoogleAuthenticator
from src.sheets.client import SheetsClient


def main():
    """Demonstrate Google Sheets operations."""
    print("Google Sheets Integration Example")
    print("=" * 50)
    
    # Authenticate
    auth = GoogleAuthenticator()
    creds = auth.get_credentials(['sheets'])
    
    # Initialize Sheets client
    sheets = SheetsClient(creds)
    
    # Example 1: Create a new spreadsheet
    print("\n1. Creating a new spreadsheet...")
    try:
        spreadsheet = sheets.create_spreadsheet(
            title="Test Spreadsheet - Google Tools Integration",
            sheet_names=["Data", "Summary"]
        )
        spreadsheet_id = spreadsheet['spreadsheetId']
        print(f"Spreadsheet URL: {spreadsheet['spreadsheetUrl']}")
        
        # Example 2: Write data to the spreadsheet
        print("\n2. Writing data to the spreadsheet...")
        data = [
            ["Name", "Age", "City"],
            ["Alice", 30, "New York"],
            ["Bob", 25, "San Francisco"],
            ["Charlie", 35, "Chicago"]
        ]
        
        sheets.write_values(
            spreadsheet_id=spreadsheet_id,
            range_name="Data!A1",
            values=data
        )
        
        # Example 3: Read data back
        print("\n3. Reading data from the spreadsheet...")
        values = sheets.read_values(
            spreadsheet_id=spreadsheet_id,
            range_name="Data!A1:C4"
        )
        
        print("Data read from spreadsheet:")
        for row in values:
            print(f"  {row}")
        
        # Example 4: Append new data
        print("\n4. Appending new data...")
        new_data = [
            ["David", 28, "Boston"]
        ]
        
        sheets.append_values(
            spreadsheet_id=spreadsheet_id,
            range_name="Data!A1",
            values=new_data
        )
        
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n✓ Google Sheets examples completed!")


if __name__ == '__main__':
    main()
