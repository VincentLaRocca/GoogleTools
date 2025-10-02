# Multi-AI Framework - Workstation Setup Guide

## 🚀 **Quick Setup for New Workstations**

This guide helps you set up the Multi-AI Agent Orchestration Framework on additional workstations.

## 📋 **Prerequisites**

### **Required Software**
- Python 3.8+ 
- Git (for code sharing)
- Google Chrome/Edge (for OAuth)
- Code editor (VS Code/Cursor recommended)

### **Required Accounts**
- Google Account with Workspace access
- OpenAI API key (for GPT-4)
- Google AI Studio access (for Gemini)

## ⚡ **5-Minute Setup**

### **Step 1: Get the Framework Files**
```bash
# Option A: Copy from main workstation
# Copy the entire AI_Orchestration_Hub folder

# Option B: Download key files
# Download these essential files:
# - apis/google_workspace.py
# - workflows/orchestrator.py  
# - FRAMEWORK_DOCUMENTATION.md
# - requirements.txt
```

### **Step 2: Install Dependencies**
```bash
pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
pip install pandas numpy yfinance rich pyyaml
```

### **Step 3: Setup Google Credentials**
1. **Use Existing Credentials**: Copy `credentials/oauth-credentials.json` from main workstation
2. **Or Create New**: Download from Google Cloud Console
3. **Place in**: `credentials/oauth-credentials.json`

### **Step 4: Test Connection**
```python
from apis.google_workspace import GoogleWorkspaceIntegration

gw = GoogleWorkspaceIntegration()
if gw.authenticate():
    print("✅ Connected to Google Workspace!")
    
    # Test document creation
    doc = gw.create_document("Test from New Workstation")
    print(f"✅ Created test document: {doc['title']}")
else:
    print("❌ Authentication failed")
```

## 🎯 **Framework Access Points**

### **Shared Google Workspace Resources**

#### **Live Data Sources**
- **Bitcoin Data**: https://docs.google.com/spreadsheets/d/1yH4UOYWh6rZrW-SoHayRADBLHo0_-BDicgz51TgIF0A
- **Project Tracker**: https://docs.google.com/spreadsheets/d/1j5Za1larixJLgWuyttq3wXTQdhYEf1PK48NO4siZ0nk

#### **Analysis Templates**
- **Main Analysis Report**: https://docs.google.com/document/d/1QOTWMs-QhEmxL2vy4UJbFHZq-PqDHfym-Os-GdZjqpY
- **Claude Analysis Prompts**: https://docs.google.com/document/d/1H08qARml5J_35BTo_QXS-8hn-wifaDtz_v_DaXD82wc
- **GPT-4 Enhancement Prompts**: https://docs.google.com/document/d/1TEG2y66LzwrIlqxsiSyurBCK3VG4ukHOWINrp3T-zhk
- **Gemini Validation Prompts**: https://docs.google.com/document/d/1e1EKPTXohuyixa47qS42tpeDc9F8eqoLNKkZCpjWtY0

#### **Project Workspaces**
- **Main Project Folder**: https://drive.google.com/drive/folders/1loFB6wIMYu19vutmtxeR4DKn9Fi06SHy

## 🤖 **Claude Integration Instructions**

### **For Claude on New Workstations**

#### **Context to Provide Claude:**
```
I'm working with a Multi-AI Agent Orchestration Framework that uses Google Workspace as a central hub. Here's what you need to know:

FRAMEWORK OVERVIEW:
- Uses Google Workspace (Docs, Sheets, Drive) as central data repository
- Coordinates analysis between Claude (you), GPT-4, and Gemini
- Specializes in Bitcoin/financial analysis workflows
- Maintains audit trails and quality scoring

YOUR ROLE AS CLAUDE:
- Primary analyst for deep technical analysis
- Focus on pattern recognition and risk assessment
- Use structured analysis templates
- Provide confidence scores for conclusions

KEY RESOURCES:
- Bitcoin Data: https://docs.google.com/spreadsheets/d/1yH4UOYWh6rZrW-SoHayRADBLHo0_-BDicgz51TgIF0A
- Analysis Templates: https://docs.google.com/document/d/1H08qARml5J_35BTo_QXS-8hn-wifaDtz_v_DaXD82wc
- Framework Docs: [Provide FRAMEWORK_DOCUMENTATION.md content]

WORKFLOW PATTERN:
1. Access data from Google Sheets/Docs
2. Perform deep technical analysis
3. Document findings in structured format
4. Coordinate with GPT-4 for enhancement
5. Work with Gemini for validation
6. Compile final recommendations

Please acknowledge understanding of this framework and confirm you can access the Google Workspace resources.
```

## 🔄 **Standard Workflows**

### **Workflow 1: Bitcoin Analysis**
```python
# On any workstation
from workflows.orchestrator import AIOrchestrator

orchestrator = AIOrchestrator()

# Access shared Bitcoin data
bitcoin_sheet_id = "1yH4UOYWh6rZrW-SoHayRADBLHo0_-BDicgz51TgIF0A"

# Create analysis document
analysis_doc = orchestrator.google.create_document(
    f"Bitcoin_Analysis_{datetime.now().strftime('%Y%m%d')}",
    "# Bitcoin Analysis Report\n\n[Analysis will be added here]"
)

# Claude: Analyze the data using the prompt templates
# GPT-4: Enhance with strategic insights  
# Gemini: Validate with current market data
```

### **Workflow 2: Document Processing**
```python
# Process any document through multi-AI pipeline
result = orchestrator.run_analysis_pipeline(
    document_id="your_document_id",
    analysis_type="comprehensive"
)
```

### **Workflow 3: Email Processing**
```python
# Process emails marked for AI analysis
orchestrator.process_email_to_analysis("label:AI_Input")
```

## 📊 **Quality Standards**

### **Analysis Output Format**
```markdown
# Analysis Report

## Executive Summary
[Key findings and recommendations]

## Methodology
[Analysis approach and tools used]

## Detailed Findings
[Comprehensive analysis with supporting data]

## Risk Assessment
[Identified risks and mitigation strategies]

## Recommendations
[Actionable next steps]

## Confidence Scores
- Accuracy: X/10
- Completeness: X/10
- Reliability: X/10

## AI Tools Used
- Claude: [Specific contributions]
- GPT-4: [Enhancement areas]
- Gemini: [Validation results]
```

## 🔧 **Troubleshooting**

### **Common Issues**

#### **Authentication Problems**
```python
# Test authentication
from apis.google_workspace import GoogleWorkspaceIntegration
gw = GoogleWorkspaceIntegration()
print(gw.authenticate())  # Should return True
```

#### **API Quota Issues**
- Check Google Cloud Console for API limits
- Implement rate limiting in workflows
- Use batch operations when possible

#### **Permission Errors**
- Verify Google Workspace access
- Check file sharing permissions
- Ensure proper OAuth scopes

## 📚 **Documentation References**

### **Essential Reading**
1. **FRAMEWORK_DOCUMENTATION.md** - Complete system overview
2. **Google Workspace API Docs** - API reference
3. **Analysis Templates** - Standardized formats

### **Code Examples**
- `bitcoin_analysis_workflow.py` - Complete Bitcoin analysis
- `orchestrator.py` - Main workflow coordination
- `google_workspace.py` - API integration

## 🎯 **Success Checklist**

### **Workstation Ready When:**
- ✅ Can authenticate with Google Workspace
- ✅ Can create documents and sheets
- ✅ Can access shared resources
- ✅ Can run sample workflows
- ✅ Claude understands framework context

### **First Day Tasks**
1. ✅ Complete setup and authentication
2. ✅ Run test workflow
3. ✅ Access shared Bitcoin data
4. ✅ Create sample analysis document
5. ✅ Coordinate with other AI agents

## 🚀 **Ready to Deploy**

Your workstation is ready when you can successfully:
- Access the shared Google Workspace resources
- Run the multi-AI coordination workflows
- Contribute to collaborative analysis projects
- Maintain quality standards across all outputs

**Welcome to the Multi-AI Agent Orchestration Framework!** 🎉
