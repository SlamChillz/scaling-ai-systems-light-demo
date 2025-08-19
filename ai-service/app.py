from flask import Flask, jsonify
import os
import time
import random
from threading import Lock

app = Flask(__name__)

request_count = 0
lock = Lock()
LOAD_THRESHOLD = int(os.getenv('LOAD_THRESHOLD', 10))

@app.route('/process')
def process():
    global request_count
    
    with lock:
        request_count += 1
        current_load = request_count
    
    # Simulate AI processing
    processing_time = random.uniform(0.1, 1.0)  # Random delay
    
    # Simulate high load if threshold is exceeded
    if current_load > LOAD_THRESHOLD:
        processing_time *= 2  # Double processing time under load
    
    time.sleep(processing_time)
    
    with lock:
        request_count -= 1
    
    return jsonify({
        "service": "ai-service",
        "processing_time": processing_time,
        "current_load": current_load,
        "message": "Processed AI request"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8001)
