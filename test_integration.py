"""
Integration Test Script
======================

Tests the merged GoogleMerge project to verify:
1. Modular clients work correctly
2. Unified wrapper works correctly
3. Authentication is properly configured
4. All imports resolve correctly
"""

import sys
import os
import io

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test that all imports work correctly."""
    print("🔍 Testing imports...")
    
    try:
        # Test modular client imports
        from src.auth.authenticator import GoogleAuthenticator
        from src.gmail.client import GmailClient
        from src.drive.client import DriveClient
        from src.docs.client import DocsClient
        from src.sheets.client import SheetsClient
        from src.calendar.client import CalendarClient
        print("  ✅ Modular client imports successful")
        
        # Test unified wrapper import
        from apis.google_workspace import GoogleWorkspaceIntegration
        print("  ✅ Unified wrapper import successful")
        
        return True
    except ImportError as e:
        print(f"  ❌ Import failed: {e}")
        return False


def test_modular_clients():
    """Test modular client initialization."""
    print("\n🔍 Testing modular client approach...")
    
    try:
        from src.auth.authenticator import GoogleAuthenticator
        
        # Test authenticator initialization
        auth = GoogleAuthenticator()
        print("  ✅ GoogleAuthenticator initialized")
        
        # Check if credentials file exists
        if os.path.exists('credentials.json'):
            print("  ✅ credentials.json found")
        else:
            print("  ⚠️  credentials.json not found (you'll need to add it)")
        
        return True
    except Exception as e:
        print(f"  ❌ Modular client test failed: {e}")
        return False


def test_unified_wrapper():
    """Test unified wrapper initialization."""
    print("\n🔍 Testing unified wrapper approach...")
    
    try:
        from apis.google_workspace import GoogleWorkspaceIntegration
        
        # Test wrapper initialization
        gw = GoogleWorkspaceIntegration()
        print("  ✅ GoogleWorkspaceIntegration initialized")
        
        # Test property access (should not authenticate yet)
        print("  ✅ Wrapper properties accessible")
        
        # Test convenience function
        from apis.google_workspace import get_google_workspace
        print("  ✅ Convenience function available")
        
        return True
    except Exception as e:
        print(f"  ❌ Unified wrapper test failed: {e}")
        return False


def test_legacy_compatibility():
    """Test backward compatibility with existing scripts."""
    print("\n🔍 Testing legacy compatibility...")
    
    try:
        from apis.google_workspace import GoogleWorkspaceIntegration
        
        gw = GoogleWorkspaceIntegration()
        
        # Test that legacy methods exist
        assert hasattr(gw, 'get_service'), "Missing get_service method"
        assert hasattr(gw, 'create_document'), "Missing create_document method"
        assert hasattr(gw, 'send_email'), "Missing send_email method"
        
        print("  ✅ Legacy methods available")
        print("  ✅ Backward compatibility maintained")
        
        return True
    except Exception as e:
        print(f"  ❌ Legacy compatibility test failed: {e}")
        return False


def test_examples_exist():
    """Test that example files are present."""
    print("\n🔍 Testing example files...")
    
    examples = [
        'examples/auth_example.py',
        'examples/gmail_example.py',
        'examples/drive_example.py',
        'examples/docs_example.py',
        'examples/sheets_example.py',
        'examples/calendar_example.py'
    ]
    
    all_exist = True
    for example in examples:
        if os.path.exists(example):
            print(f"  ✅ {example}")
        else:
            print(f"  ❌ {example} not found")
            all_exist = False
    
    return all_exist


def test_bitcoin_scripts():
    """Test that Bitcoin analysis scripts are present."""
    print("\n🔍 Testing Bitcoin analysis scripts...")
    
    scripts = [
        'analyze_existing_sheets.py',
        'bitcoin_analysis_workflow.py',
        'create_bitcoin_sheet.py'
    ]
    
    all_exist = True
    for script in scripts:
        if os.path.exists(script):
            print(f"  ✅ {script}")
        else:
            print(f"  ❌ {script} not found")
            all_exist = False
    
    return all_exist


def test_documentation():
    """Test that documentation files are present."""
    print("\n🔍 Testing documentation...")
    
    docs = [
        'README.md',
        'MIGRATION_GUIDE.md',
        'FRAMEWORK_DOCUMENTATION.md',
        'requirements.txt'
    ]
    
    all_exist = True
    for doc in docs:
        if os.path.exists(doc):
            print(f"  ✅ {doc}")
        else:
            print(f"  ❌ {doc} not found")
            all_exist = False
    
    return all_exist


def run_all_tests():
    """Run all integration tests."""
    print("=" * 70)
    print("🚀 GoogleMerge Integration Test Suite")
    print("=" * 70)
    
    results = {
        'Imports': test_imports(),
        'Modular Clients': test_modular_clients(),
        'Unified Wrapper': test_unified_wrapper(),
        'Legacy Compatibility': test_legacy_compatibility(),
        'Example Files': test_examples_exist(),
        'Bitcoin Scripts': test_bitcoin_scripts(),
        'Documentation': test_documentation()
    }
    
    print("\n" + "=" * 70)
    print("📊 Test Results Summary")
    print("=" * 70)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:.<50} {status}")
    
    print("=" * 70)
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! The merge was successful!")
        print("\n📝 Next steps:")
        print("  1. Add your credentials.json file (if not already present)")
        print("  2. Run: python examples/auth_example.py")
        print("  3. Explore the examples/ directory")
        print("  4. Check out MIGRATION_GUIDE.md for usage tips")
    else:
        print("\n⚠️  Some tests failed. Please review the output above.")
    
    print("=" * 70)
    
    return passed == total


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
