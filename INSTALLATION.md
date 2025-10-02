# Installation Guide - GoogleMerge

## 📦 Installing from GitHub

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git
- Google Cloud account (for OAuth credentials)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/GoogleMerge.git
cd GoogleMerge
```

### Step 2: Install Dependencies

#### Option A: Using pip (Recommended)

```bash
pip install -r requirements.txt
```

#### Option B: Using a Virtual Environment (Best Practice)

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Step 3: Set Up Google Cloud Credentials

#### 3.1 Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Note your project ID

#### 3.2 Enable Required APIs

Enable the following APIs for your project:
- ✅ Gmail API
- ✅ Google Drive API
- ✅ Google Docs API
- ✅ Google Sheets API
- ✅ Google Calendar API

**Quick Link:** https://console.cloud.google.com/apis/library

#### 3.3 Create OAuth 2.0 Credentials

1. Go to **APIs & Services** > **Credentials**
2. Click **+ CREATE CREDENTIALS** > **OAuth client ID**
3. If prompted, configure the OAuth consent screen:
   - User Type: **External** (or Internal if using Google Workspace)
   - App name: `GoogleMerge` (or your preferred name)
   - User support email: Your email
   - Developer contact: Your email
   - Scopes: Add the scopes you'll use (or configure later)
   - Test users: Add your email (for External apps)
4. Create OAuth client ID:
   - Application type: **Desktop app**
   - Name: `GoogleMerge Desktop Client`
5. Click **CREATE**
6. Download the JSON file
7. **Rename it to `credentials.json`**
8. **Place it in the project root directory** (`GoogleMerge/credentials.json`)

⚠️ **IMPORTANT:** Never commit `credentials.json` to Git! It's already in `.gitignore`.

### Step 4: First Run - Authentication

Run the authentication example to generate your access token:

```bash
python examples/auth_example.py
```

This will:
1. Open your browser for Google authentication
2. Ask you to authorize the application
3. Create a `token.json` file (also gitignored)
4. Confirm successful authentication

### Step 5: Verify Installation

Run the integration test suite:

```bash
python test_integration.py
```

Expected output: **All 7/7 tests passed** ✅

## 🚀 Quick Test

Try a simple script to confirm everything works:

```python
from apis.google_workspace import GoogleWorkspaceIntegration

# Initialize
gw = GoogleWorkspaceIntegration()

# Authenticate (will use existing token.json)
if gw.authenticate():
    print("✅ GoogleMerge is ready!")
    
    # Optional: Create a test document
    # doc = gw.create_document("Test from GoogleMerge")
    # print(f"Created document: {doc['documentId']}")
```

## 📁 Project Structure After Installation

```
GoogleMerge/
├── src/                    # ✅ Installed
├── apis/                   # ✅ Installed
├── examples/               # ✅ Installed
├── credentials.json        # ⚠️  YOU MUST ADD THIS
├── token.json             # ✅ Auto-generated on first auth
├── requirements.txt        # ✅ Installed
└── [other files]          # ✅ Installed
```

## 🔧 Configuration Options

### Custom Credentials Location

If you want to store credentials elsewhere:

```python
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration(
    credentials_file='/path/to/your/credentials.json',
    token_file='/path/to/your/token.json'
)
```

### Environment Variables (Optional)

Create a `.env` file for additional configuration:

```bash
# .env
GOOGLE_CREDENTIALS_PATH=./credentials.json
GOOGLE_TOKEN_PATH=./token.json
```

Then load in your code:

```python
from dotenv import load_dotenv
import os

load_dotenv()

from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration(
    credentials_file=os.getenv('GOOGLE_CREDENTIALS_PATH'),
    token_file=os.getenv('GOOGLE_TOKEN_PATH')
)
```

## 🐛 Troubleshooting

### Issue: "No module named 'google'"

**Solution:** Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: "credentials.json not found"

**Solution:** You need to create and download OAuth credentials from Google Cloud Console (see Step 3)

### Issue: "Access blocked: This app's request is invalid"

**Solution:** 
1. Make sure you've enabled the required APIs in Google Cloud Console
2. Add your email as a test user in OAuth consent screen
3. Verify the OAuth scopes in your consent screen configuration

### Issue: "Token has been expired or revoked"

**Solution:** Delete `token.json` and re-authenticate
```bash
rm token.json  # or del token.json on Windows
python examples/auth_example.py
```

### Issue: Import errors on Windows

**Solution:** Make sure you're running from the project directory
```bash
cd GoogleMerge
python your_script.py
```

## 🔒 Security Best Practices

1. ✅ **Never commit credentials.json or token.json** (already in .gitignore)
2. ✅ **Use environment variables** for sensitive data in production
3. ✅ **Restrict OAuth scopes** to only what you need
4. ✅ **Regularly rotate credentials** if compromised
5. ✅ **Use service accounts** for production deployments
6. ✅ **Enable 2FA** on your Google account

## 📚 Next Steps

After successful installation:

1. ✅ Read `QUICK_START.md` for common usage patterns
2. ✅ Explore `examples/` directory for code samples
3. ✅ Review `README.md` for comprehensive documentation
4. ✅ Check `MIGRATION_GUIDE.md` if migrating from another project
5. ✅ Try Bitcoin analysis tools (if interested)

## 🆘 Getting Help

- **Documentation:** See `README.md`, `QUICK_START.md`, `FRAMEWORK_DOCUMENTATION.md`
- **Examples:** Check `examples/` directory
- **Issues:** Create an issue on GitHub
- **Testing:** Run `python test_integration.py`

## 📋 Dependency List

Core dependencies installed from `requirements.txt`:

- **Google APIs:** google-auth, google-api-python-client, google-auth-oauthlib
- **Data Processing:** pandas, numpy, openpyxl
- **AI/ML:** openai, anthropic, google-generativeai
- **Utilities:** python-dotenv, pyyaml, requests
- **Development:** pytest, black, flake8, mypy

## ✅ Installation Checklist

- [ ] Python 3.8+ installed
- [ ] Repository cloned
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Google Cloud project created
- [ ] Required APIs enabled
- [ ] OAuth credentials created and downloaded
- [ ] `credentials.json` placed in project root
- [ ] First authentication completed (`python examples/auth_example.py`)
- [ ] `token.json` generated
- [ ] Integration tests passed (`python test_integration.py`)
- [ ] Ready to code! 🎉

---

**Installation Complete!** You're ready to use GoogleMerge.

For quick usage examples, see `QUICK_START.md`.
