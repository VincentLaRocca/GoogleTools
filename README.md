# Google Workspace Integration & AI Orchestration Hub 🚀

## Overview

A comprehensive Python framework that combines modular Google Workspace API clients with AI orchestration capabilities. This merged project integrates the best of both worlds:

- **Modular Google API Clients**: Clean, type-safe interfaces for Gmail, Drive, Docs, Sheets, and Calendar
- **AI Orchestration**: Automated workflows for multi-AI processing pipelines
- **Bitcoin Analysis Tools**: Specialized scripts for cryptocurrency data analysis

## Quick Start Guide

Your AI orchestration platform is ready! This system integrates Google Workspace with multiple AI tools to create powerful automated workflows.

### 1. Authentication Setup

1. **Go to Google Cloud Console**: https://console.cloud.google.com/
2. **Create/Select Project**: Create a new project or select existing
3. **Enable APIs**:
   - Google Drive API
   - Google Docs API  
   - Google Sheets API
   - Gmail API

4. **Create OAuth Credentials**:
   - Go to APIs & Services > Credentials
   - Create OAuth 2.0 Client ID
   - Application type: Desktop application
   - Download JSON file
   - Save as: `credentials/oauth-credentials.json`

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. First Run

#### Option A: Using the Unified Wrapper (Recommended for Orchestration)

```python
# Test Google integration with unified wrapper
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration()
if gw.authenticate():
    print("Ready to orchestrate!")
    
    # Create your first AI analysis document
    doc = gw.create_document("My First AI Analysis")
    print(f"Created: {doc['title']}")
```

#### Option B: Using Modular Clients (Recommended for Specific Tasks)

```python
# Use individual modular clients
from src.auth.authenticator import GoogleAuthenticator
from src.docs.client import DocsClient
from src.gmail.client import GmailClient

# Authenticate
auth = GoogleAuthenticator()
creds = auth.get_credentials(['docs', 'gmail'])

# Use specific clients
docs = DocsClient(creds)
gmail = GmailClient(creds)

# Create document
doc = docs.create_document("My Analysis")
docs.append_text(doc['documentId'], "Analysis content here...")

# Send notification email
gmail.send_email(
    to='recipient@example.com',
    subject='Analysis Complete',
    body='Your analysis is ready!'
)
```

### 4. Email Processing Setup

1. **Create Gmail Labels**:
   - `AI_Input` - Emails to process
   - `AI_Processing` - Currently being processed  
   - `AI_Completed` - Finished processing

2. **Run Email Processor**:
```python
from workflows.orchestrator import AIOrchestrator

orchestrator = AIOrchestrator()
orchestrator.process_email_to_analysis("label:AI_Input")
```

### 5. Project Workspace Creation

```python
# Create organized workspace for a project
orchestrator = AIOrchestrator()
workspace = orchestrator.create_project_workspace("MyProject")
```

### 6. Integration with Cursor/Claude

In Cursor, you can now:

1. **Read from Google Docs**: Access analysis documents
2. **Write to Google Docs**: Update documents with AI insights
3. **Coordinate workflows**: Use the orchestrator to manage multi-AI processes

### Example Workflow

```
Email arrives → Gmail (AI_Input label)
    ↓
Orchestrator detects new email
    ↓
Creates Google Doc for analysis
    ↓
Claude (via Cursor) analyzes content
    ↓
Updates Google Doc with findings
    ↓
GPT-4 enhances analysis
    ↓
Gemini validates facts
    ↓
Final report generated
    ↓
Email moved to AI_Completed
```

## File Structure

```
GoogleMerge/
├── src/                        # Modular Google API clients
│   ├── auth/                   # OAuth authentication
│   ├── gmail/                  # Gmail client
│   ├── drive/                  # Drive client
│   ├── docs/                   # Docs client
│   ├── sheets/                 # Sheets client
│   └── calendar/               # Calendar client
├── apis/
│   └── google_workspace.py     # Unified Google API wrapper
├── workflows/
│   └── orchestrator.py         # Main workflow coordinator (if exists)
├── examples/                   # Usage examples for each API
│   ├── auth_example.py
│   ├── gmail_example.py
│   ├── drive_example.py
│   ├── docs_example.py
│   ├── sheets_example.py
│   └── calendar_example.py
├── analyze_existing_sheets.py  # Bitcoin sheet analysis
├── bitcoin_analysis_workflow.py # Bitcoin workflow automation
├── create_bitcoin_sheet.py     # Bitcoin sheet creation
├── credentials.json            # Your OAuth credentials (add this)
├── token.json                  # Access token (auto-generated)
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Key Features

### 🔗 **Modular Google Workspace API Clients**
- **Gmail**: Send, read, manage emails with attachments
- **Drive**: Upload, download, organize files and folders
- **Docs**: Create, edit, format documents programmatically
- **Sheets**: Read, write, batch update spreadsheet data
- **Calendar**: Create, update, manage calendar events
- **Type-safe**: Full type hints for better IDE support
- **Error handling**: Comprehensive error messages

### 🎯 **Unified Orchestration Wrapper**
- Single interface for all Google services
- Automatic authentication management
- Lazy-loaded clients for efficiency
- Backward compatibility with legacy code

### 🤖 **Multi-AI Coordination**
- Claude via Cursor for deep analysis
- GPT-4 for creative enhancement
- Gemini for fact validation
- Coordinated processing pipelines

### 📊 **Workflow Management**
- Automated email processing
- Project workspace creation
- Progress tracking and logging
- Quality scoring and metrics

### 💰 **Bitcoin Analysis Tools**
- Analyze existing Bitcoin sheets
- Create structured Bitcoin data sheets
- Automated workflow for crypto analysis
- Integration with AI for insights

### 📝 **Document Templates**
- Analysis report templates
- Workflow tracking sheets
- AI prompt libraries
- Standardized formats

## Next Steps

1. **Test authentication** with Google APIs
2. **Create your first project workspace**
3. **Set up email labels** for processing
4. **Integrate with your existing AI tools**
5. **Customize workflows** for your specific needs

## Example Commands

```python
# Initialize orchestrator
from workflows.orchestrator import AIOrchestrator
orchestrator = AIOrchestrator()

# Create project workspace
project = orchestrator.create_project_workspace("Bitcoin_Analysis")

# Process emails for AI analysis
orchestrator.process_email_to_analysis("label:AI_Input")

# Run analysis pipeline on a document
results = orchestrator.run_analysis_pipeline("document_id", "comprehensive")

# Create AI prompt library
orchestrator.create_ai_prompt_library()

# Check workflow status
orchestrator.get_workflow_status()
```

## Troubleshooting

- **Authentication issues**: Check oauth-credentials.json file
- **API errors**: Verify APIs are enabled in Google Cloud Console
- **Permission errors**: Ensure proper scopes in authentication
- **Import errors**: Make sure all dependencies are installed

## Advanced Usage

### Custom Workflows

You can create custom workflows by extending the `AIOrchestrator` class:

```python
class CustomOrchestrator(AIOrchestrator):
    def my_custom_workflow(self):
        # Your custom logic here
        pass
```

### Integration with Other Tools

The system is designed to integrate with:
- Cursor/Claude for code and analysis
- OpenAI GPT models
- Google Gemini
- Custom AI tools via API

Happy orchestrating! 🎉

---

*Built for seamless AI workflow automation with Google Workspace*
