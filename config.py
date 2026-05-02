import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = os.environ.get('SECRET_KEY', 'ecomira-secret-key-change-in-production-2024')
DATABASE = os.path.join(BASE_DIR, 'ecomira.db')
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload
SESSION_PERMANENT = True
PERMANENT_SESSION_LIFETIME = 86400  # 24 hours in seconds
