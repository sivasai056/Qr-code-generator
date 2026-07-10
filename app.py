from flask import Flask
from backend.routes import main
from config import Config
from database.db import initialize_database
app = Flask(
    __name__,
    template_folder="frontend/templates",
    static_folder="frontend/static"
)
app.config.from_object(Config)

app.register_blueprint(main)

# Initialize database
initialize_database()

if __name__ == "__main__":
    app.run(debug=True)