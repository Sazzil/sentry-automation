from flask import Blueprint, render_template, jsonify

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return jsonify({
        'message': 'Sentry Automation Service',
        'status': 'running',
        'version': '1.0.0'
    })

@main_bp.route('/health')
def health_check():
    return jsonify({
        'status': 'healthy',
        'service': 'sentry-automation'
    })