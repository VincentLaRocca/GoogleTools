"""Example: Create and manage Google Calendar events."""

import sys
import os
from datetime import datetime, timedelta

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.auth.authenticator import GoogleAuthenticator
from src.calendar.client import CalendarClient


def main():
    """Demonstrate Google Calendar operations."""
    print("Google Calendar Integration Example")
    print("=" * 50)
    
    # Authenticate
    auth = GoogleAuthenticator()
    creds = auth.get_credentials(['calendar'])
    
    # Initialize Calendar client
    calendar = CalendarClient(creds)
    
    # Example 1: List upcoming events
    print("\n1. Listing upcoming events...")
    events = calendar.list_events(max_results=5)
    
    if events:
        print(f"Found {len(events)} upcoming events:")
        for event in events:
            start = event['start'].get('dateTime', event['start'].get('date'))
            print(f"  - {event['summary']} at {start}")
    else:
        print("No upcoming events found.")
    
    # Example 2: Create a new event
    print("\n2. Creating a test event...")
    try:
        start_time = datetime.utcnow() + timedelta(days=1)
        end_time = start_time + timedelta(hours=1)
        
        event = calendar.create_event(
            summary="Test Event - Google Tools Integration",
            start_time=start_time,
            end_time=end_time,
            description="This is a test event created via the Calendar API",
            location="Virtual"
        )
        print(f"Event created successfully!")
    except Exception as e:
        print(f"Error creating event: {e}")
    
    print("\n✓ Google Calendar examples completed!")


if __name__ == '__main__':
    main()
