"""
Configuration file for the Hospital Management System.
"""
import os

class Config:
    # Secret key for session security
    SECRET_KEY = os.environ.get('SECRET_KEY', 'hospital-secret-key-2024')

    # Database path
    DATABASE = os.path.join(os.path.dirname(__file__), 'hospital.db')

    # Upload folder
    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads', 'prescriptions')
    ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg'}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload

    # Anthropic API Key (optional, for AI summary)
    ANTHROPIC_API_KEY = os.environ.get('ANTHROPIC_API_KEY', '')
