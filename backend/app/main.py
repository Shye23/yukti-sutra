from flask import Flask
from app.api.routes import api

def create_app():
    app = Flask(__name__)
    
    # Register API routes
    app.register_blueprint(api)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)