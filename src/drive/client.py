"""Google Drive API client for file management."""

import io
from typing import List, Optional, Dict, Any
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload, MediaIoBaseDownload
from google.oauth2.credentials import Credentials


class DriveClient:
    """Client for interacting with Google Drive API."""
    
    def __init__(self, credentials: Credentials):
        """
        Initialize Drive client.
        
        Args:
            credentials: Valid Google OAuth 2.0 credentials
        """
        self.service = build('drive', 'v3', credentials=credentials)
    
    def upload_file(
        self,
        file_path: str,
        folder_id: Optional[str] = None,
        file_name: Optional[str] = None,
        mime_type: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Upload a file to Google Drive.
        
        Args:
            file_path: Local path to the file
            folder_id: Parent folder ID (optional)
            file_name: Name for the file in Drive (defaults to local filename)
            mime_type: MIME type of the file (auto-detected if not provided)
        
        Returns:
            Uploaded file metadata
        """
        file_metadata = {
            'name': file_name or file_path.split('/')[-1].split('\\')[-1]
        }
        
        if folder_id:
            file_metadata['parents'] = [folder_id]
        
        media = MediaFileUpload(file_path, mimetype=mime_type, resumable=True)
        
        file = self.service.files().create(
            body=file_metadata,
            media_body=media,
            fields='id, name, mimeType, webViewLink'
        ).execute()
        
        print(f"File uploaded successfully! ID: {file['id']}")
        return file
    
    def download_file(self, file_id: str, destination_path: str) -> None:
        """
        Download a file from Google Drive.
        
        Args:
            file_id: The file ID in Drive
            destination_path: Local path to save the file
        """
        request = self.service.files().get_media(fileId=file_id)
        
        with io.FileIO(destination_path, 'wb') as fh:
            downloader = MediaIoBaseDownload(fh, request)
            done = False
            while not done:
                status, done = downloader.next_chunk()
                print(f"Download progress: {int(status.progress() * 100)}%")
        
        print(f"File downloaded to {destination_path}")
    
    def list_files(
        self,
        query: str = '',
        max_results: int = 10,
        order_by: str = 'modifiedTime desc'
    ) -> List[Dict[str, Any]]:
        """
        List files in Google Drive.
        
        Args:
            query: Search query (e.g., "name contains 'report'")
            max_results: Maximum number of files to return
            order_by: Sort order (e.g., 'modifiedTime desc', 'name')
        
        Returns:
            List of file metadata
        """
        results = self.service.files().list(
            q=query,
            pageSize=max_results,
            orderBy=order_by,
            fields='files(id, name, mimeType, modifiedTime, size, webViewLink)'
        ).execute()
        
        files = results.get('files', [])
        return files
    
    def create_folder(self, folder_name: str, parent_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Create a new folder in Google Drive.
        
        Args:
            folder_name: Name of the folder
            parent_id: Parent folder ID (optional)
        
        Returns:
            Created folder metadata
        """
        file_metadata = {
            'name': folder_name,
            'mimeType': 'application/vnd.google-apps.folder'
        }
        
        if parent_id:
            file_metadata['parents'] = [parent_id]
        
        folder = self.service.files().create(
            body=file_metadata,
            fields='id, name, webViewLink'
        ).execute()
        
        print(f"Folder created! ID: {folder['id']}")
        return folder
    
    def delete_file(self, file_id: str) -> None:
        """
        Delete a file from Google Drive.
        
        Args:
            file_id: The file ID to delete
        """
        self.service.files().delete(fileId=file_id).execute()
        print(f"File {file_id} deleted successfully!")
    
    def share_file(
        self,
        file_id: str,
        email: str,
        role: str = 'reader',
        notify: bool = True
    ) -> Dict[str, Any]:
        """
        Share a file with a user.
        
        Args:
            file_id: The file ID to share
            email: Email address of the user
            role: Permission role ('reader', 'writer', 'commenter')
            notify: Send notification email
        
        Returns:
            Permission metadata
        """
        permission = {
            'type': 'user',
            'role': role,
            'emailAddress': email
        }
        
        result = self.service.permissions().create(
            fileId=file_id,
            body=permission,
            sendNotificationEmail=notify,
            fields='id'
        ).execute()
        
        print(f"File shared with {email} as {role}")
        return result
