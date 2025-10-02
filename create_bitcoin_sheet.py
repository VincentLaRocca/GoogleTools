"""
Create Bitcoin Price History Google Sheet
========================================

Creates a comprehensive Bitcoin price history sheet for AI analysis workflows.
"""

import sys
import os
from datetime import datetime, timedelta
import yfinance as yf
import pandas as pd

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from apis.google_workspace import GoogleWorkspaceIntegration

def create_bitcoin_price_sheet():
    """Create a comprehensive Bitcoin price history Google Sheet"""
    print("🚀 Bitcoin Price History Sheet Creator")
    print("=" * 60)
    
    # Initialize Google integration
    google = GoogleWorkspaceIntegration()
    
    # 1. List existing sheets first
    print("\\n📊 Checking your existing Google Sheets...")
    try:
        drive_service = google.get_service('drive', 'v3')
        
        # Search for spreadsheets
        results = drive_service.files().list(
            q="mimeType='application/vnd.google-apps.spreadsheet'",
            pageSize=10,
            fields="files(id, name, createdTime)"
        ).execute()
        
        sheets = results.get('files', [])
        
        if sheets:
            print(f"✅ Found {len(sheets)} existing spreadsheets:")
            for i, sheet in enumerate(sheets, 1):
                print(f"   {i}. {sheet['name']}")
                print(f"      URL: https://docs.google.com/spreadsheets/d/{sheet['id']}")
        else:
            print("📝 No existing spreadsheets found")
            
    except Exception as e:
        print(f"⚠️  Could not list existing sheets: {e}")
    
    # 2. Get Bitcoin price data
    print("\\n📈 Fetching Bitcoin price data...")
    try:
        # Download Bitcoin data from 2020 to present
        btc = yf.download('BTC-USD', start='2020-01-01', progress=False)
        
        if btc.empty:
            print("❌ No Bitcoin data retrieved")
            return None
        
        # Reset index and clean data
        btc.reset_index(inplace=True)
        btc.columns = ['Date', 'Open', 'High', 'Low', 'Close', 'Adj_Close', 'Volume']
        
        # Add calculated fields for AI analysis
        btc['Daily_Return'] = btc['Close'].pct_change()
        btc['Price_Change'] = btc['Close'] - btc['Open']
        btc['Price_Change_Pct'] = (btc['Close'] - btc['Open']) / btc['Open'] * 100
        btc['Volatility_20D'] = btc['Daily_Return'].rolling(window=20).std()
        btc['SMA_20'] = btc['Close'].rolling(window=20).mean()
        btc['SMA_50'] = btc['Close'].rolling(window=50).mean()
        btc['RSI_14'] = calculate_rsi(btc['Close'], 14)
        
        # Format dates
        btc['Date'] = btc['Date'].dt.strftime('%Y-%m-%d')
        
        # Round numerical values
        numeric_columns = ['Open', 'High', 'Low', 'Close', 'Adj_Close', 'Daily_Return', 
                         'Price_Change', 'Price_Change_Pct', 'Volatility_20D', 'SMA_20', 'SMA_50', 'RSI_14']
        for col in numeric_columns:
            if col in btc.columns:
                btc[col] = btc[col].round(2)
        
        # Format volume
        btc['Volume'] = btc['Volume'].astype(int)
        
        print(f"✅ Retrieved {len(btc)} days of Bitcoin data")
        print(f"📅 Date range: {btc['Date'].iloc[0]} to {btc['Date'].iloc[-1]}")
        
    except Exception as e:
        print(f"❌ Error fetching Bitcoin data: {e}")
        return None
    
    # 3. Create Google Sheet
    print("\\n📊 Creating Bitcoin Price History Google Sheet...")
    try:
        sheet_title = f"Bitcoin_Price_History_AI_Analysis_{datetime.now().strftime('%Y%m%d')}"
        spreadsheet = google.create_spreadsheet(sheet_title)
        
        if not spreadsheet:
            print("❌ Failed to create spreadsheet")
            return None
        
        spreadsheet_id = spreadsheet['spreadsheetId']
        sheet_url = f"https://docs.google.com/spreadsheets/d/{spreadsheet_id}"
        
        print(f"✅ Created spreadsheet: {sheet_title}")
        print(f"🔗 URL: {sheet_url}")
        
        # 4. Insert data into sheet
        print("📝 Inserting Bitcoin data...")
        sheets_service = google.get_service('sheets', 'v4')
        
        # Prepare data for insertion
        values = [btc.columns.tolist()] + btc.values.tolist()
        
        # Insert data
        body = {'values': values}
        result = sheets_service.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id,
            range='A1',
            valueInputOption='RAW',
            body=body
        ).execute()
        
        print(f"✅ Inserted {len(values)} rows of data")
        
        # 5. Format the sheet
        print("🎨 Formatting spreadsheet...")
        format_requests = [
            # Header row formatting
            {
                "repeatCell": {
                    "range": {
                        "sheetId": 0,
                        "startRowIndex": 0,
                        "endRowIndex": 1
                    },
                    "cell": {
                        "userEnteredFormat": {
                            "backgroundColor": {"red": 1.0, "green": 0.6, "blue": 0.0},
                            "textFormat": {"bold": True, "foregroundColor": {"red": 1.0, "green": 1.0, "blue": 1.0}}
                        }
                    },
                    "fields": "userEnteredFormat(backgroundColor,textFormat)"
                }
            },
            # Freeze header row
            {
                "updateSheetProperties": {
                    "properties": {
                        "sheetId": 0,
                        "gridProperties": {"frozenRowCount": 1}
                    },
                    "fields": "gridProperties.frozenRowCount"
                }
            },
            # Auto-resize columns
            {
                "autoResizeDimensions": {
                    "dimensions": {
                        "sheetId": 0,
                        "dimension": "COLUMNS",
                        "startIndex": 0,
                        "endIndex": 15
                    }
                }
            }
        ]
        
        # Apply formatting
        body = {'requests': format_requests}
        sheets_service.spreadsheets().batchUpdate(
            spreadsheetId=spreadsheet_id,
            body=body
        ).execute()
        
        print("✅ Spreadsheet formatted successfully")
        
        # 6. Success summary
        print("\\n🎉 SUCCESS! Bitcoin Price History Sheet Created!")
        print("=" * 60)
        print(f"📊 Sheet Name: {sheet_title}")
        print(f"🔗 URL: {sheet_url}")
        print(f"📈 Data Points: {len(btc)} days")
        print(f"📅 Date Range: {btc['Date'].iloc[0]} to {btc['Date'].iloc[-1]}")
        print(f"💰 Price Range: ${btc['Close'].min():.2f} to ${btc['Close'].max():.2f}")
        
        print("\\n📋 Data Columns Available for AI Analysis:")
        for i, col in enumerate(btc.columns, 1):
            print(f"   {i:2d}. {col}")
        
        print("\\n🤖 Ready for AI Analysis!")
        print("   • Perfect input for your Bitcoin Strategy Framework")
        print("   • Contains price data, technical indicators, and volatility metrics")
        print("   • Use with Claude, GPT-4, or Gemini for comprehensive analysis")
        print("   • Integrate with your AI Orchestration Hub workflows")
        
        return {
            'url': sheet_url,
            'spreadsheet_id': spreadsheet_id,
            'data_rows': len(btc),
            'date_range': f"{btc['Date'].iloc[0]} to {btc['Date'].iloc[-1]}"
        }
        
    except Exception as e:
        print(f"❌ Error creating spreadsheet: {e}")
        return None

def calculate_rsi(prices, window=14):
    """Calculate RSI (Relative Strength Index)"""
    delta = prices.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

if __name__ == "__main__":
    result = create_bitcoin_price_sheet()
    
    if result:
        print("\\n✅ Bitcoin sheet creation completed successfully!")
        print("🚀 Your AI Orchestration Hub now has comprehensive Bitcoin data!")
    else:
        print("\\n❌ Bitcoin sheet creation failed")
        print("💡 Check your Google API credentials and try again")
