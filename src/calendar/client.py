"""Google Calendar API client for event management."""

from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials


class CalendarClient:
    """Client for interacting with Google Calendar API."""
    
    def __init__(self, credentials: Credentials):
        """
        Initialize Calendar client.
        
        Args:
            credentials: Valid Google OAuth 2.0 credentials
        """
        self.service = build('calendar', 'v3', credentials=credentials)
    
    def create_event(
        self,
        summary: str,
        start_time: datetime,
        end_time: datetime,
        description: Optional[str] = None,
        location: Optional[str] = None,
        attendees: Optional[List[str]] = None,
        timezone: str = 'UTC'
    ) -> Dict[str, Any]:
        """
        Create a calendar event.
        
        Args:
            summary: Event title
            start_time: Event start datetime
            end_time: Event end datetime
            description: Event description
            location: Event location
            attendees: List of attendee email addresses
            timezone: Timezone for the event
        
        Returns:
            Created event metadata
        """
        event = {
            'summary': summary,
            'start': {
                'dateTime': start_time.isoformat(),
                'timeZone': timezone,
            },
            'end': {
                'dateTime': end_time.isoformat(),
                'timeZone': timezone,
            },
        }
        
        if description:
            event['description'] = description
        
        if location:
            event['location'] = location
        
        if attendees:
            event['attendees'] = [{'email': email} for email in attendees]
        
        result = self.service.events().insert(
            calendarId='primary',
            body=event,
            sendUpdates='all' if attendees else 'none'
        ).execute()
        
        print(f"Event created! ID: {result['id']}")
        return result
    
    def list_events(
        self,
        max_results: int = 10,
        time_min: Optional[datetime] = None,
        time_max: Optional[datetime] = None
    ) -> List[Dict[str, Any]]:
        """
        List upcoming calendar events.
        
        Args:
            max_results: Maximum number of events to return
            time_min: Lower bound for event start time (defaults to now)
            time_max: Upper bound for event start time
        
        Returns:
            List of event metadata
        """
        if time_min is None:
            time_min = datetime.utcnow()
        
        params = {
            'calendarId': 'primary',
            'timeMin': time_min.isoformat() + 'Z',
            'maxResults': max_results,
            'singleEvents': True,
            'orderBy': 'startTime'
        }
        
        if time_max:
            params['timeMax'] = time_max.isoformat() + 'Z'
        
        events_result = self.service.events().list(**params).execute()
        events = events_result.get('items', [])
        
        return events
    
    def get_event(self, event_id: str) -> Dict[str, Any]:
        """
        Get event details.
        
        Args:
            event_id: The event ID
        
        Returns:
            Event metadata
        """
        event = self.service.events().get(
            calendarId='primary',
            eventId=event_id
        ).execute()
        
        return event
    
    def update_event(
        self,
        event_id: str,
        summary: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        description: Optional[str] = None,
        location: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Update an existing event.
        
        Args:
            event_id: The event ID to update
            summary: New event title
            start_time: New start datetime
            end_time: New end datetime
            description: New description
            location: New location
        
        Returns:
            Updated event metadata
        """
        event = self.get_event(event_id)
        
        if summary:
            event['summary'] = summary
        if description:
            event['description'] = description
        if location:
            event['location'] = location
        if start_time:
            event['start']['dateTime'] = start_time.isoformat()
        if end_time:
            event['end']['dateTime'] = end_time.isoformat()
        
        updated_event = self.service.events().update(
            calendarId='primary',
            eventId=event_id,
            body=event
        ).execute()
        
        print(f"Event {event_id} updated successfully!")
        return updated_event
    
    def delete_event(self, event_id: str) -> None:
        """
        Delete a calendar event.
        
        Args:
            event_id: The event ID to delete
        """
        self.service.events().delete(
            calendarId='primary',
            eventId=event_id
        ).execute()
        
        print(f"Event {event_id} deleted successfully!")
