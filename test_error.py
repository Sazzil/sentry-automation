#!/usr/bin/env python3
"""
Test script to simulate errors that will trigger Sentry alerts
Run this after configuring Sentry in your application
"""
import sentry_sdk
from sentry_sdk import capture_exception

# Initialize Sentry (use your DSN)
sentry_sdk.init(
    dsn="https://35a24e348226d202b426a0d5a71f4d08@o4507582058856448.ingest.de.sentry.io/4507978702848080",
    traces_sample_rate=1.0
)

def test_division_by_zero():
    """Simulate a division by zero error"""
    try:
        result = 10 / 0
    except ZeroDivisionError as e:
        capture_exception(e)
        print("✓ Division by zero error sent to Sentry")

def test_key_error():
    """Simulate a key error"""
    try:
        data = {"name": "test"}
        value = data["nonexistent_key"]
    except KeyError as e:
        capture_exception(e)
        print("✓ Key error sent to Sentry")

def test_custom_error():
    """Simulate a custom application error"""
    try:
        raise ValueError("Custom application error for testing webhook")
    except ValueError as e:
        capture_exception(e)
        print("✓ Custom error sent to Sentry")

if __name__ == "__main__":
    print("🧪 Generating test errors for Sentry...")

    test_division_by_zero()
    test_key_error()
    test_custom_error()

    print("\n✅ Test errors generated!")
    print("📧 Check Sentry dashboard and JIRA for automated issue creation")
    print("🔗 Webhook should process these errors and create JIRA tickets")