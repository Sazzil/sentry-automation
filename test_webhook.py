#!/usr/bin/env python3
"""
Test script to simulate Sentry webhook payload and test JIRA integration
"""
import requests
import json

# Sample Sentry webhook payload
SENTRY_WEBHOOK_PAYLOAD = {
    "action": "created",
    "data": {
        "event": {
            "type": "error",
            "title": "ZeroDivisionError: division by zero",
            "message": "division by zero",
            "stacktrace": {
                "frames": [
                    {
                        "filename": "test_app.py",
                        "function": "calculate_average",
                        "lineno": 42
                    },
                    {
                        "filename": "main.py",
                        "function": "process_data",
                        "lineno": 15
                    }
                ]
            }
        },
        "project": {
            "name": "lentho"
        }
    },
    "url": "https://luminalogik.sentry.io/issues/12345/"
}

def test_local_webhook():
    """Test webhook against local Flask app"""
    url = "http://127.0.0.1:5000/webhook/sentry"

    try:
        response = requests.post(
            url,
            json=SENTRY_WEBHOOK_PAYLOAD,
            headers={"Content-Type": "application/json"}
        )

        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")

        if response.status_code == 200:
            result = response.json()
            if result.get('jira_issue'):
                print(f"JIRA Issue Created: {result['jira_issue']}")
            else:
                print("No JIRA issue was created")

    except requests.exceptions.ConnectionError:
        print("Flask app not running on localhost:5000")
        print("   Start with: cd src && python app.py")
    except Exception as e:
        print(f"Error: {e}")

def test_render_webhook(render_url):
    """Test webhook against deployed Render app"""
    url = f"{render_url}/webhook/sentry"

    try:
        response = requests.post(
            url,
            json=SENTRY_WEBHOOK_PAYLOAD,
            headers={"Content-Type": "application/json"}
        )

        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    print("Testing webhook integration...")
    print("\n1. Testing Local Flask App:")
    test_local_webhook()

    print("\n2. To test Render deployment:")
    print("   Update render_url and run: test_render_webhook('https://your-app.onrender.com')")