from flask import Flask, jsonify
import requests
import psycopg2
import os
import random

app = Flask(__name__)

AI_SERVICE_URL = os.getenv('AI_SERVICE_URL')
DB_URL = os.getenv('DB_URL')

@app.route('/')
def handle_request():
    response = requests.get(f"{AI_SERVICE_URL}/process")
    # Randomly choose between DB or AI operation
    if random.random() > 0.5:
        # Call AI service
        response = requests.get(f"{AI_SERVICE_URL}/process")
        return jsonify({
            "service": "frontend",
            "ai_response": response.json(),
            "message": "Called AI service"
        })
    else:
        # Call DB
        conn = psycopg2.connect(DB_URL)
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM requests")
        count = cur.fetchone()[0]
        cur.close()
        conn.close()
        return jsonify({
            "service": "frontend",
            "db_count": count,
            "message": "Called database"
        })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
