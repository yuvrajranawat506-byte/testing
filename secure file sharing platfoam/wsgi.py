import sys
import os

# Add the project directory to the sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

# Create uploads directory if it doesn't exist to prevent errors on server restart
upload_dir = os.path.join(os.path.abspath(os.path.dirname(__file__)), "backend", "uploads")
os.makedirs(upload_dir, exist_ok=True)

# Import the Flask app
from backend.app import app

if __name__ == "__main__":
    app.run()
