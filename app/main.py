from flask import Flask
from flask_cors import CORS
from app.routes.predict_routes import predict_bp
from app.routes.chart_routes import chart_bp

def create_app():
    app = Flask(__name__)
    CORS(app)

    app.register_blueprint(predict_bp)
    app.register_blueprint(chart_bp)

    return app