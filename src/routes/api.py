from flask import Blueprint, jsonify, request
from services.sentry_service import SentryService
from services.jira_service import JiraService

api_bp = Blueprint('api', __name__)

@api_bp.route('/sentry/issues')
def get_sentry_issues():
    """Get Sentry issues"""
    try:
        sentry_service = SentryService()
        issues = sentry_service.get_issues()
        return jsonify({
            'success': True,
            'data': issues
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/jira/create-issue', methods=['POST'])
def create_jira_issue():
    """Create a JIRA issue from Sentry data"""
    try:
        data = request.get_json()
        jira_service = JiraService()
        issue = jira_service.create_issue(data)
        return jsonify({
            'success': True,
            'data': issue
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/webhook/sentry', methods=['POST'])
def sentry_webhook():
    """Handle Sentry webhooks"""
    try:
        data = request.get_json()
        # Process Sentry webhook data
        # This would typically trigger JIRA issue creation
        return jsonify({
            'success': True,
            'message': 'Webhook processed successfully'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500