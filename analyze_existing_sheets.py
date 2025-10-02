"""
Analyze Existing Bitcoin Sheets for AI Analysis
==============================================

Analyzes your existing Google Sheets to determine which are best for AI analysis.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from apis.google_workspace import GoogleWorkspaceIntegration

def analyze_bitcoin_sheets():
    """Analyze existing Bitcoin sheets for AI analysis suitability"""
    print("🔍 Analyzing Your Existing Bitcoin Sheets for AI Analysis")
    print("=" * 70)
    
    google = GoogleWorkspaceIntegration()
    
    # Bitcoin sheets to analyze
    bitcoin_sheets = [
        {
            'name': 'BTC-USD',
            'id': '1yH4UOYWh6rZrW-SoHayRADBLHo0_-BDicgz51TgIF0A'
        },
        {
            'name': 'BitcoinData', 
            'id': '1BUkALMnqvc4zbxkW7B676fUbE5g0gJz1BEQTOxuTwlI'
        },
        {
            'name': 'Bitcoin_Strategy_Analysis_Tracker',
            'id': '1j5Za1larixJLgWuyttq3wXTQdhYEf1PK48NO4siZ0nk'
        }
    ]
    
    suitable_sheets = []
    
    for sheet_info in bitcoin_sheets:
        print(f"\\n📊 Analyzing: {sheet_info['name']}")
        print(f"🔗 URL: https://docs.google.com/spreadsheets/d/{sheet_info['id']}")
        print("-" * 50)
        
        try:
            sheets_service = google.get_service('sheets', 'v4')
            
            # Get sheet data (first 100 rows to analyze structure)
            result = sheets_service.spreadsheets().values().get(
                spreadsheetId=sheet_info['id'],
                range='A1:Z100'
            ).execute()
            
            values = result.get('values', [])
            
            if not values:
                print("❌ Sheet appears to be empty")
                continue
            
            # Analyze the data structure
            headers = values[0] if values else []
            data_rows = len(values) - 1 if len(values) > 1 else 0
            
            print(f"📋 Headers: {headers}")
            print(f"📈 Data rows: {data_rows}")
            
            # Check for Bitcoin/financial data indicators
            bitcoin_indicators = ['bitcoin', 'btc', 'price', 'close', 'open', 'high', 'low', 'volume', 'date', 'time']
            found_indicators = []
            
            for header in headers:
                if isinstance(header, str):
                    for indicator in bitcoin_indicators:
                        if indicator.lower() in header.lower():
                            found_indicators.append(header)
                            break
            
            # Analyze data quality
            if data_rows > 0 and len(headers) > 0:
                # Sample some data rows
                sample_data = values[1:min(6, len(values))]  # First 5 data rows
                
                print(f"📊 Sample data (first 5 rows):")
                for i, row in enumerate(sample_data, 1):
                    print(f"   Row {i}: {row[:5]}...")  # Show first 5 columns
                
                # Determine suitability
                suitability_score = 0
                suitability_reasons = []
                
                # Check for Bitcoin indicators
                if found_indicators:
                    suitability_score += 3
                    suitability_reasons.append(f"✅ Bitcoin indicators: {found_indicators}")
                
                # Check for sufficient data
                if data_rows >= 100:
                    suitability_score += 2
                    suitability_reasons.append(f"✅ Sufficient data: {data_rows} rows")
                elif data_rows >= 30:
                    suitability_score += 1
                    suitability_reasons.append(f"⚠️  Moderate data: {data_rows} rows")
                
                # Check for time series data
                date_columns = [h for h in headers if isinstance(h, str) and any(d in h.lower() for d in ['date', 'time', 'timestamp'])]
                if date_columns:
                    suitability_score += 2
                    suitability_reasons.append(f"✅ Time series data: {date_columns}")
                
                # Check for price data
                price_columns = [h for h in headers if isinstance(h, str) and any(p in h.lower() for p in ['price', 'close', 'open', 'high', 'low'])]
                if price_columns:
                    suitability_score += 2
                    suitability_reasons.append(f"✅ Price data: {price_columns}")
                
                # Overall assessment
                if suitability_score >= 5:
                    assessment = "🌟 EXCELLENT for AI Analysis"
                    suitable_sheets.append({**sheet_info, 'score': suitability_score, 'assessment': 'excellent'})
                elif suitability_score >= 3:
                    assessment = "✅ GOOD for AI Analysis"
                    suitable_sheets.append({**sheet_info, 'score': suitability_score, 'assessment': 'good'})
                elif suitability_score >= 1:
                    assessment = "⚠️  FAIR for AI Analysis"
                    suitable_sheets.append({**sheet_info, 'score': suitability_score, 'assessment': 'fair'})
                else:
                    assessment = "❌ NOT suitable for AI Analysis"
                
                print(f"\\n🎯 Assessment: {assessment}")
                print(f"📊 Suitability Score: {suitability_score}/9")
                
                for reason in suitability_reasons:
                    print(f"   {reason}")
                
            else:
                print("❌ No data found in sheet")
                
        except Exception as e:
            print(f"❌ Error analyzing sheet: {e}")
    
    # Summary and recommendations
    print("\\n" + "=" * 70)
    print("📋 ANALYSIS SUMMARY & RECOMMENDATIONS")
    print("=" * 70)
    
    if suitable_sheets:
        # Sort by score
        suitable_sheets.sort(key=lambda x: x['score'], reverse=True)
        
        print(f"✅ Found {len(suitable_sheets)} sheets suitable for AI analysis:")
        
        for i, sheet in enumerate(suitable_sheets, 1):
            print(f"\\n{i}. 🏆 {sheet['name']} (Score: {sheet['score']}/9)")
            print(f"   🔗 URL: https://docs.google.com/spreadsheets/d/{sheet['id']}")
            print(f"   🎯 Assessment: {sheet['assessment'].upper()}")
            
            if sheet['assessment'] == 'excellent':
                print("   💡 Recommendation: Perfect for comprehensive AI analysis")
                print("      • Use with Claude for deep technical analysis")
                print("      • Ideal for GPT-4 strategy development")
                print("      • Great for Gemini fact-checking and validation")
            elif sheet['assessment'] == 'good':
                print("   💡 Recommendation: Good for focused AI analysis")
                print("      • Suitable for specific analysis tasks")
                print("      • May need data enrichment for comprehensive analysis")
            else:
                print("   💡 Recommendation: Use for supplementary analysis")
                print("      • Good for context and background information")
        
        # Best sheet recommendation
        best_sheet = suitable_sheets[0]
        print(f"\\n🌟 RECOMMENDED PRIMARY SHEET:")
        print(f"   📊 {best_sheet['name']}")
        print(f"   🔗 https://docs.google.com/spreadsheets/d/{best_sheet['id']}")
        print(f"   🎯 This sheet is optimal for your AI Orchestration Hub!")
        
        # Integration instructions
        print(f"\\n🤖 INTEGRATION WITH AI ORCHESTRATION HUB:")
        print(f"   1. Use this sheet ID in your workflows: {best_sheet['id']}")
        print(f"   2. Reference in Claude analysis prompts")
        print(f"   3. Include in GPT-4 strategy development")
        print(f"   4. Use for Gemini validation and fact-checking")
        
    else:
        print("❌ No sheets found suitable for AI analysis")
        print("💡 Consider creating a new Bitcoin price history sheet")
    
    return suitable_sheets

if __name__ == "__main__":
    results = analyze_bitcoin_sheets()
    print("\\n✅ Sheet analysis complete!")
