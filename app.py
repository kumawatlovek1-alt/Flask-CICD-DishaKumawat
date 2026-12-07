"""
Flask Backend REST API for Jenkins CI/CD Assignment
Author: Disha Kumawat
"""

import os
import time
from datetime import datetime, timezone
from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

START_TIME = time.time()
APP_NAME = os.environ.get("APP_NAME", "flask-backend")
APP_VERSION = os.environ.get("APP_VERSION", "1.0.0")
ENVIRONMENT = os.environ.get("FLASK_ENV", "production")
PORT = int(os.environ.get("PORT", 5000))


@app.route("/", methods=["GET"])
def index():
    """Root route showing backend status and available endpoints."""
    return jsonify(
        {
            "service": APP_NAME,
            "status": "running",
            "version": APP_VERSION,
            "environment": ENVIRONMENT,
            "port": PORT,
            "message": "Flask Backend is running smoothly on AWS EC2!",
            "endpoints": ["/", "/health", "/api/message"],
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    ), 200


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint used by Jenkins pipeline and Express frontend."""
    uptime_seconds = round(time.time() - START_TIME, 2)
    return jsonify(
        {
            "status": "healthy",
            "service": APP_NAME,
            "version": APP_VERSION,
            "uptime_seconds": uptime_seconds,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    ), 200


@app.route("/api/message", methods=["GET"])
def get_message():
    """API endpoint returning a welcome message for the Express frontend."""
    return jsonify(
        {
            "status": "success",
            "message": "Hello from Flask Backend! CI/CD pipeline deployment is working.",
            "author": "Disha Kumawat",
            "service": APP_NAME,
            "version": APP_VERSION,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    ), 200


if __name__ == "__main__":
    debug_mode = ENVIRONMENT == "development"
    app.run(host="0.0.0.0", port=PORT, debug=debug_mode)
