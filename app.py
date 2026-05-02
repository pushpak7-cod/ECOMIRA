import os
from datetime import timedelta
from flask import Flask
from flask_bcrypt import Bcrypt
from config import SECRET_KEY, UPLOAD_FOLDER, PERMANENT_SESSION_LIFETIME
from database import init_db, bcrypt as db_bcrypt

app = Flask(__name__)
app.secret_key = SECRET_KEY
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.permanent_session_lifetime = timedelta(seconds=PERMANENT_SESSION_LIFETIME)

# Init bcrypt
db_bcrypt.init_app(app)

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Register blueprints
from routes.auth import auth_bp
from routes.user import user_bp
from routes.initiatives import initiatives_bp
from routes.tokens import tokens_bp
from routes.community import community_bp
from routes.leaderboard import leaderboard_bp
from routes.gov import gov_bp

app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(initiatives_bp)
app.register_blueprint(tokens_bp)
app.register_blueprint(community_bp)
app.register_blueprint(leaderboard_bp)
app.register_blueprint(gov_bp)

# Initialize database
with app.app_context():
    init_db()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
