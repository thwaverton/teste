from flask import Flask
from app.controllers.processo_controller import processo_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(processo_bp, url_prefix='/api')
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5003)
