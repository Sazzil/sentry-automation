import requests
from requests.auth import HTTPBasicAuth
from config.settings import Config
import json

class JiraService:
    def __init__(self):
        self.url = Config.JIRA_URL
        self.username = Config.JIRA_USERNAME
        self.api_token = Config.JIRA_API_TOKEN
        self.project_key = Config.JIRA_PROJECT_KEY

    def create_issue(self, issue_data):
        """Create a JIRA issue"""
        if not all([self.url, self.username, self.api_token, self.project_key]):
            raise ValueError("Missing JIRA configuration")

        url = f"{self.url}/rest/api/2/issue"
        auth = HTTPBasicAuth(self.username, self.api_token)
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

        # Default issue structure
        payload = {
            "fields": {
                "project": {
                    "key": self.project_key
                },
                "summary": issue_data.get("summary", "Automated issue from Sentry"),
                "description": issue_data.get("description", "No description provided"),
                "issuetype": {
                    "name": issue_data.get("issue_type", "Bug")
                }
            }
        }

        # Add priority if provided
        if "priority" in issue_data:
            payload["fields"]["priority"] = {"name": issue_data["priority"]}

        response = requests.post(
            url,
            auth=auth,
            headers=headers,
            data=json.dumps(payload)
        )
        response.raise_for_status()

        return response.json()

    def search_issues(self, jql):
        """Search for JIRA issues using JQL"""
        if not all([self.url, self.username, self.api_token]):
            raise ValueError("Missing JIRA configuration")

        url = f"{self.url}/rest/api/2/search"
        auth = HTTPBasicAuth(self.username, self.api_token)
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

        params = {
            "jql": jql,
            "maxResults": 50
        }

        response = requests.get(url, auth=auth, headers=headers, params=params)
        response.raise_for_status()

        return response.json()