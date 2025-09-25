import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'

    # Sentry Configuration
    SENTRY_DSN = os.getenv('SENTRY_DSN')
    SENTRY_AUTH_TOKEN = os.getenv('SENTRY_AUTH_TOKEN')
    SENTRY_ORG = os.getenv('SENTRY_ORG')
    SENTRY_PROJECT = os.getenv('SENTRY_PROJECT')

    # JIRA Configuration
    JIRA_URL = os.getenv('JIRA_URL')
    JIRA_USERNAME = os.getenv('JIRA_USERNAME')
    JIRA_API_TOKEN = os.getenv('JIRA_API_TOKEN')
    JIRA_PROJECT_KEY = os.getenv('JIRA_PROJECT_KEY')

    # Database Configuration
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///sentry_automation.db')

    # Logging Configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

class TestingConfig(Config):
    TESTING = True
    DATABASE_URL = 'sqlite:///:memory:'