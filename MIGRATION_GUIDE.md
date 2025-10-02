# Migration Guide: google-tools-integration → GoogleMerge

## Overview

This guide helps you transition from the separate `google-tools-integration` project to the merged `GoogleMerge` project, which combines modular Google API clients with AI orchestration capabilities.

## What Changed?

### ✅ What Stayed the Same

1. **All modular clients** (`src/` directory) remain unchanged
2. **Authentication flow** works exactly the same way
3. **API methods** have the same signatures
4. **credentials.json** and **token.json** are compatible

### 🆕 What's New

1. **Unified wrapper** (`apis/google_workspace.py`) for orchestration
2. **AI integration** capabilities for multi-AI workflows
3. **Bitcoin analysis tools** for cryptocurrency data
4. **Enhanced examples** showing both modular and unified approaches
5. **Merged dependencies** in a single `requirements.txt`

## Migration Steps

### Step 1: Update Your Imports

#### Old Code (google-tools-integration)
```python
from src.auth.authenticator import GoogleAuthenticator
from src.gmail.client import GmailClient

auth = GoogleAuthenticator()
creds = auth.get_credentials(['gmail'])
gmail = GmailClient(creds)
```

#### New Code (GoogleMerge) - Option A: Keep Using Modular Clients
```python
# No changes needed! The modular clients work exactly the same
from src.auth.authenticator import GoogleAuthenticator
from src.gmail.client import GmailClient

auth = GoogleAuthenticator()
creds = auth.get_credentials(['gmail'])
gmail = GmailClient(creds)
```

#### New Code (GoogleMerge) - Option B: Use Unified Wrapper
```python
# Simpler approach for orchestration
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration()
gw.authenticate()

# Access clients via properties
gw.gmail.send_email(to='user@example.com', subject='Test', body='Hello')
```

### Step 2: Update File Paths

If you had hardcoded paths to the old project:

```python
# Old
sys.path.append('/path/to/google-tools-integration')

# New
sys.path.append('/path/to/GoogleMerge')
```

### Step 3: Reinstall Dependencies

```bash
cd c:\Users\vlaro\Code\GoogleMerge
pip install -r requirements.txt
```

## Code Examples

### Example 1: Gmail Operations

#### Before (google-tools-integration)
```python
from src.auth.authenticator import GoogleAuthenticator
from src.gmail.client import GmailClient

auth = GoogleAuthenticator()
creds = auth.get_credentials(['gmail'])
gmail = GmailClient(creds)

gmail.send_email(
    to='recipient@example.com',
    subject='Test Email',
    body='This is a test'
)
```

#### After (GoogleMerge - Unified)
```python
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration()
gw.authenticate(['gmail'])

gw.send_email(
    to='recipient@example.com',
    subject='Test Email',
    body='This is a test'
)
```

### Example 2: Multi-Service Operations

#### Before (google-tools-integration)
```python
from src.auth.authenticator import GoogleAuthenticator
from src.docs.client import DocsClient
from src.sheets.client import SheetsClient

auth = GoogleAuthenticator()
creds = auth.get_credentials(['docs', 'sheets'])

docs = DocsClient(creds)
sheets = SheetsClient(creds)

doc = docs.create_document('Report')
sheet = sheets.create_spreadsheet('Data')
```

#### After (GoogleMerge - Unified)
```python
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration()
gw.authenticate()

doc = gw.create_document('Report')
sheet = gw.create_spreadsheet('Data')
```

### Example 3: Using Legacy get_service() Method

The unified wrapper provides backward compatibility:

```python
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration()
gw.authenticate()

# Legacy method still works
sheets_service = gw.get_service('sheets', 'v4')
result = sheets_service.spreadsheets().values().get(
    spreadsheetId='your-sheet-id',
    range='A1:B10'
).execute()
```

## Benefits of Migration

### 1. **Flexibility**
- Use modular clients for specific tasks
- Use unified wrapper for orchestration
- Mix and match as needed

### 2. **AI Integration**
- Access to AI orchestration workflows
- Multi-AI coordination capabilities
- Bitcoin analysis tools

### 3. **Better Organization**
- All Google integrations in one place
- Consistent authentication across services
- Shared credentials and tokens

### 4. **Enhanced Features**
- Lazy-loaded clients for efficiency
- Automatic authentication management
- Comprehensive error handling

## Compatibility Matrix

| Feature | google-tools-integration | GoogleMerge |
|---------|-------------------------|-------------|
| Modular clients | ✅ | ✅ |
| Type hints | ✅ | ✅ |
| OAuth 2.0 auth | ✅ | ✅ |
| Unified wrapper | ❌ | ✅ |
| AI orchestration | ❌ | ✅ |
| Bitcoin tools | ❌ | ✅ |
| Examples | ✅ | ✅ |

## Troubleshooting

### Issue: Import errors after migration

**Solution**: Make sure you're in the correct directory and have installed dependencies:
```bash
cd c:\Users\vlaro\Code\GoogleMerge
pip install -r requirements.txt
```

### Issue: Authentication fails

**Solution**: Copy your credentials and token files:
```bash
# If you have existing credentials
copy c:\Users\vlaro\Code\google-tools-integration\credentials.json c:\Users\vlaro\Code\GoogleMerge\
copy c:\Users\vlaro\Code\google-tools-integration\token.json c:\Users\vlaro\Code\GoogleMerge\
```

### Issue: Old scripts still reference google-tools-integration

**Solution**: Update the sys.path or move scripts to GoogleMerge directory:
```python
import sys
sys.path.insert(0, r'c:\Users\vlaro\Code\GoogleMerge')
```

## Next Steps

1. ✅ Review the merged project structure
2. ✅ Test authentication with your credentials
3. ✅ Run example scripts to verify functionality
4. ✅ Update your existing scripts to use new imports
5. ✅ Explore AI orchestration features
6. ✅ Try Bitcoin analysis tools

## Support

- Check `examples/` directory for working code samples
- Review `README.md` for comprehensive documentation
- Refer to `FRAMEWORK_DOCUMENTATION.md` for detailed API docs

---

**Migration completed successfully!** 🎉

Your code will continue to work with minimal changes, and you now have access to enhanced orchestration and AI integration capabilities.
