# Quick Start Guide - GoogleMerge

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies (1 min)

```bash
cd c:\Users\vlaro\Code\GoogleMerge
pip install -r requirements.txt
```

### Step 2: Add Credentials (2 min)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create OAuth 2.0 credentials (Desktop app)
3. Download as `credentials.json`
4. Place in `c:\Users\vlaro\Code\GoogleMerge\credentials.json`

### Step 3: Test Authentication (1 min)

```bash
python examples/auth_example.py
```

### Step 4: Choose Your Approach (1 min)

#### Option A: Unified Wrapper (Easiest)

```python
from apis.google_workspace import GoogleWorkspaceIntegration

# One-liner initialization
gw = GoogleWorkspaceIntegration()
gw.authenticate()

# Use any service
gw.send_email(to='user@example.com', subject='Test', body='Hello!')
doc = gw.create_document('My Doc')
sheet = gw.create_spreadsheet('My Sheet')
```

#### Option B: Modular Clients (Most Flexible)

```python
from src.auth.authenticator import GoogleAuthenticator
from src.gmail.client import GmailClient
from src.docs.client import DocsClient

# Authenticate once
auth = GoogleAuthenticator()
creds = auth.get_credentials(['gmail', 'docs'])

# Use specific clients
gmail = GmailClient(creds)
docs = DocsClient(creds)

gmail.send_email(to='user@example.com', subject='Test', body='Hello!')
doc = docs.create_document('My Doc')
```

## 📚 Common Tasks

### Send an Email

```python
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration()
gw.authenticate()

gw.send_email(
    to='recipient@example.com',
    subject='Hello from Python',
    body='This is a test email',
    html=False
)
```

### Create a Google Doc

```python
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration()
gw.authenticate()

doc = gw.create_document('My Analysis Report')
gw.append_to_doc(doc['documentId'], 'Report content here...')
```

### Work with Google Sheets

```python
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration()
gw.authenticate()

# Create sheet
sheet = gw.create_spreadsheet('Data Analysis')

# Write data
data = [
    ['Name', 'Value'],
    ['Item 1', 100],
    ['Item 2', 200]
]
gw.write_sheet_values(sheet['spreadsheetId'], 'Sheet1!A1', data)

# Read data
values = gw.read_sheet_values(sheet['spreadsheetId'], 'Sheet1!A1:B10')
print(values)
```

### Upload to Google Drive

```python
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration()
gw.authenticate()

# Create folder
folder = gw.create_folder('My Project Files')

# Upload file
file = gw.upload_file(
    file_path='report.pdf',
    folder_id=folder['id']
)
print(f"File URL: {file['webViewLink']}")
```

### Create Calendar Event

```python
from apis.google_workspace import GoogleWorkspaceIntegration
from datetime import datetime, timedelta

gw = GoogleWorkspaceIntegration()
gw.authenticate()

start = datetime.now() + timedelta(days=1)
end = start + timedelta(hours=1)

event = gw.create_calendar_event(
    summary='Team Meeting',
    start_time=start.isoformat(),
    end_time=end.isoformat(),
    description='Discuss project progress',
    attendees=['team@example.com']
)
```

## 🔧 Advanced Usage

### Use Multiple Services Together

```python
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration()
gw.authenticate()

# Create analysis workflow
doc = gw.create_document('Analysis Report')
sheet = gw.create_spreadsheet('Analysis Data')
folder = gw.create_folder('Analysis Files')

# Add content
gw.append_to_doc(doc['documentId'], 'Analysis Results\n\n')
gw.write_sheet_values(sheet['spreadsheetId'], 'Sheet1!A1', [['Data', 'Value']])

# Send notification
gw.send_email(
    to='team@example.com',
    subject='Analysis Complete',
    body=f"Report: {doc['documentId']}\nData: {sheet['spreadsheetId']}"
)
```

### Bitcoin Analysis (Specialized)

```bash
# Analyze existing Bitcoin sheets
python analyze_existing_sheets.py

# Create new Bitcoin tracking sheet
python create_bitcoin_sheet.py

# Run Bitcoin analysis workflow
python bitcoin_analysis_workflow.py
```

## 🧪 Testing

Verify everything works:

```bash
python test_integration.py
```

Expected: All 7 tests pass ✅

## 📖 More Information

- **Full Documentation**: See `README.md`
- **Migration Guide**: See `MIGRATION_GUIDE.md`
- **Merge Details**: See `MERGE_SUMMARY.md`
- **Examples**: Check `examples/` directory
- **Framework Docs**: See `FRAMEWORK_DOCUMENTATION.md`

## 🆘 Troubleshooting

### "credentials.json not found"
- Download from Google Cloud Console
- Place in project root directory

### "Import error"
- Run: `pip install -r requirements.txt`
- Ensure you're in the correct directory

### "Authentication failed"
- Delete `token.json` and re-authenticate
- Check credentials.json is valid
- Ensure required APIs are enabled in Google Cloud Console

### "Module not found"
- Make sure you're running from the GoogleMerge directory
- Check Python path includes the project root

## 💡 Tips

1. **Use unified wrapper** for quick scripts and orchestration
2. **Use modular clients** for production code and specific tasks
3. **Check examples/** for working code samples
4. **Enable APIs** in Google Cloud Console before using them
5. **Store credentials securely** - never commit to git

## 🎯 Next Steps

1. ✅ Run `python test_integration.py`
2. ✅ Try examples in `examples/` directory
3. ✅ Build your first workflow
4. ✅ Explore AI orchestration features
5. ✅ Check out Bitcoin analysis tools

---

**Ready to code!** 🎉

For detailed documentation, see `README.md` or `MIGRATION_GUIDE.md`.
