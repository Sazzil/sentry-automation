import requests
from config.settings import Config

class SentryService:
    def __init__(self):
        self.auth_token = Config.SENTRY_AUTH_TOKEN
        self.org = Config.SENTRY_ORG
        self.project = Config.SENTRY_PROJECT
        self.base_url = "https://sentry.io/api/0"

    def get_issues(self, limit=10):
        """Get recent issues from Sentry"""
        if not all([self.auth_token, self.org, self.project]):
            raise ValueError("Missing Sentry configuration")

        url = f"{self.base_url}/projects/{self.org}/{self.project}/issues/"
        headers = {
            "Authorization": f"Bearer {self.auth_token}",
            "Content-Type": "application/json"
        }

        params = {
            "limit": limit,
            "statsPeriod": "24h"
        }

        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()

        return response.json()

    def get_issue_details(self, issue_id):
        """Get detailed information about a specific issue"""
        if not self.auth_token:
            raise ValueError("Missing Sentry auth token")

        url = f"{self.base_url}/issues/{issue_id}/"
        headers = {
            "Authorization": f"Bearer {self.auth_token}",
            "Content-Type": "application/json"
        }

        response = requests.get(url, headers=headers)
        response.raise_for_status()

        return response.json()