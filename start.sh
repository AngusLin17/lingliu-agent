#!/bin/bash
# Zeabur startup script - 灵流·视频号创作者Agent
# This script is used by Zeabur to start the Flask app in production

# Install dependencies
pip install -r requirements.txt -q

# Start with gunicorn production server
gunicorn app:app --bind 0.0.0.0:${PORT:-8080} --workers 2 --timeout 120
