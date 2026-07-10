import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "mysecretkey123"

    # Database
    DATABASE = "database/database.db"

    # Folder where generated QR codes are stored
    QR_FOLDER = "frontend/static/generated_qr"

    # Maximum upload size (optional)
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

    # Supported image extensions
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

    DEBUG = True