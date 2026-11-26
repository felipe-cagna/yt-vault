import os
from pathlib import Path

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import Resource
import googleapiclient.discovery
import googleapiclient.errors

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CLIENT_SECRET_FILE = PROJECT_ROOT / "credentials" / "secret.json"

class ApiClient:
    def __init__(self):
        self.scopes = ["https://www.googleapis.com/auth/youtube.readonly"]

        # Disable OAuthlib's HTTPS verification when running locally.
        # *DO NOT* leave this option enabled in production.
        os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

        self.api_service_name = "youtube"
        self.api_version = "v3"
        self.client_secrets_file = str(CLIENT_SECRET_FILE)

    def get_credentials(self) -> Credentials:
        flow = InstalledAppFlow.from_client_secrets_file(
            self.client_secrets_file,
            self.scopes
        )
        return flow.run_local_server(port=0)

    def get_api_resource(self) -> Resource:
        return googleapiclient.discovery.build(
            self.api_service_name,
            self.api_version,
            credentials=self.get_credentials()
        )