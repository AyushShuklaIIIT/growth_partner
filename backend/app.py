from flask import Flask
from flask_cors import CORS

from database.db import Base, engine
from routes.tasks import tasks_bp
from routes.progress import progress_bp
from routes.game import game_bp

app = Flask(__name__)
CORS(app)

# Create tables
Base.metadata.create_all(bind=engine)

# Register routes
app.register_blueprint(tasks_bp)
app.register_blueprint(progress_bp)
app.register_blueprint(game_bp)

@app.route("/")
def home():
    return {"status": "Growth Partner Backend Running"}

if __name__ == "__main__":
    app.run(debug=True)
