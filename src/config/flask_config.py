import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Flask configuration class"""
    SECRET_KEY = os.environ.get('SECRET_KEY')
    FLASK_ENV = os.environ.get('FLASK_ENV', 'development')
    DEBUG = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'

    # Sentry configuration
    SENTRY_DSN = os.environ.get('SENTRY_DSN')
    SENTRY_AUTH_TOKEN = os.environ.get('SENTRY_AUTH_TOKEN')
    SENTRY_ORG = os.environ.get('SENTRY_ORG')
    SENTRY_PROJECT = os.environ.get('SENTRY_PROJECT')

    # JIRA configuration
    JIRA_URL = os.environ.get('JIRA_URL')
    JIRA_USERNAME = os.environ.get('JIRA_USERNAME')
    JIRA_API_TOKEN = os.environ.get('JIRA_API_TOKEN')
    JIRA_PROJECT_KEY = os.environ.get('JIRA_PROJECT_KEY')

    # Application settings
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')