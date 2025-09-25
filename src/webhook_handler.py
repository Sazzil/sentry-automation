from flask import Blueprint, request, jsonify, current_app
import logging
import requests
import base64
from datetime import datetime, timedelta

webhook_bp = Blueprint('webhook', __name__)
logger = logging.getLogger(__name__)


@webhook_bp.route('/webhook/sentry', methods=['POST'])
def sentry_webhook():
    """Handle Sentry webhook events"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'No JSON data received'}), 400

        # Log the received webhook for debugging
        logger.info(f"Received Sentry webhook: {data.get('event_type', 'unknown')}")

        # Process Sentry event and create JIRA issue
        result = process_sentry_event(data)

        return jsonify({
            'status': 'received',
            'message': 'Webhook processed successfully',
            'jira_issue': result.get('jira_issue_key') if result else None
        }), 200

    except Exception as e:
        logger.error(f"Error processing Sentry webhook: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500


@webhook_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'sentry-automation'}), 200


@webhook_bp.route('/', methods=['GET'])
def root():
    """Root endpoint with basic info"""
    return jsonify({
        'service': 'sentry-automation',
        'status': 'running',
        'endpoints': {
            'webhook': '/webhook/sentry',
            'health': '/health'
        }
    }), 200


def process_sentry_event(data):
    """Process Sentry webhook data and create JIRA issue"""
    try:
        # Extract event details from Sentry webhook
        event = data.get('data', {}).get('event', {}) or data.get('event', {})
        project = data.get('data', {}).get('project', {}) or data.get('project', {})

        event_type = event.get('type', 'error')
        event_title = event.get('title', 'Unknown Error')
        project_name = project.get('name', 'Unknown Project')

        # Only process error events
        if event_type == 'error':
            # Extract additional details
            error_message = event.get('message', event_title)
            stack_trace = event.get('stacktrace', {})
            url = data.get('url', '')

            # Analyze who last worked on the code (simplified)
            # In real scenario, you'd analyze stack trace to find relevant files
            # and query git blame or similar to find responsible developer
            responsible_dev = analyze_responsible_developer(stack_trace, error_message)

            # Create JIRA issue
            jira_result = create_jira_issue({
                'summary': f'[{project_name}] {error_message}',
                'description': f'''
**Sentry Error Alert**

**Project:** {project_name}
**Error:** {error_message}
**Event Type:** {event_type}
**Timestamp:** {datetime.now().isoformat()}

**Sentry URL:** {url}

**Responsible Developer:** {responsible_dev}

**Stack Trace:**
{format_stack_trace(stack_trace)}

---
*Automatically created from Sentry webhook*
                '''.strip(),
                'assignee': responsible_dev
            })

            return jira_result

    except Exception as e:
        logger.error(f"Error processing Sentry event: {str(e)}")
        return None


def analyze_responsible_developer(stack_trace, error_message):
    """Analyze stack trace to determine responsible developer"""
    # Simplified logic - in real world, you'd:
    # 1. Parse stack trace to find relevant source files
    # 2. Query git blame for those files
    # 3. Find who made the most recent changes
    # 4. Return their JIRA username

    # For now, return a default assignee
    return "devteam@luminalogik.com"


def format_stack_trace(stack_trace):
    """Format stack trace for JIRA description"""
    if not stack_trace:
        return "No stack trace available"

    # Simplified formatting
    frames = stack_trace.get('frames', [])
    if not frames:
        return "Stack trace format not recognized"

    formatted = []
    for frame in frames[-5:]:  # Last 5 frames
        filename = frame.get('filename', 'unknown')
        function = frame.get('function', 'unknown')
        lineno = frame.get('lineno', 'unknown')
        formatted.append(f"  at {function} ({filename}:{lineno})")

    return "\n".join(formatted)


def create_jira_issue(issue_data):
    """Create JIRA issue via REST API"""
    try:
        jira_url = f"{current_app.config['JIRA_URL']}/rest/api/3/issue"

        # Calculate due date (7 days from now)
        due_date = (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d')

        # JIRA API payload
        payload = {
            "fields": {
                "project": {"key": current_app.config['JIRA_PROJECT_KEY']},
                "summary": issue_data['summary'],
                "description": {
                    "type": "doc",
                    "version": 1,
                    "content": [
                        {
                            "type": "paragraph",
                            "content": [
                                {
                                    "type": "text",
                                    "text": issue_data['description']
                                }
                            ]
                        }
                    ]
                },
                "issuetype": {"name": "Bug"},
                "priority": {"name": "High"},
                "duedate": due_date
            }
        }

        # Add assignee if provided
        if issue_data.get('assignee'):
            payload["fields"]["assignee"] = {"emailAddress": issue_data['assignee']}

        # Authentication
        auth_string = f"{current_app.config['JIRA_USERNAME']}:{current_app.config['JIRA_API_TOKEN']}"
        encoded_auth = base64.b64encode(auth_string.encode()).decode()

        headers = {
            'Authorization': f'Basic {encoded_auth}',
            'Content-Type': 'application/json'
        }

        response = requests.post(jira_url, json=payload, headers=headers)

        if response.status_code == 201:
            result = response.json()
            jira_issue_key = result.get('key')
            logger.info(f"Created JIRA issue: {jira_issue_key}")
            return {"jira_issue_key": jira_issue_key, "success": True}
        else:
            logger.error(f"Failed to create JIRA issue: {response.status_code} - {response.text}")
            return {"error": response.text, "success": False}

    except Exception as e:
        logger.error(f"Exception creating JIRA issue: {str(e)}")
        return {"error": str(e), "success": False}