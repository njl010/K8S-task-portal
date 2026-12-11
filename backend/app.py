import os
import math
import redis
from flask import Flask, jsonify, request

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis-0.redis-headless")
redis_port = int(os.getenv("REDIS_PORT", 6379))
cache = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)

@app.route("/api/health")
def health():
    try:
        cache.ping()
        return jsonify({"status": "healthy", "redis": "connected"}), 200
    except Exception as e:
        return jsonify({"status": "unhealthy", "error": str(e)}), 500

@app.route("/api/tasks", methods=["GET", "POST"])
def handle_tasks():
    if request.method == "POST":
        task = request.json.get("task", "Default Task")
        cache.rpush("tasks", task)
        cache.incr("task_count")
        return jsonify({"message": "Task added", "total": cache.get("task_count")}), 201
    
    tasks = cache.lrange("tasks", 0, -1)
    count = cache.get("task_count") or 0
    return jsonify({"tasks": tasks, "total_created": int(count)}), 200

@app.route("/api/stress")
def stress_cpu():
    # Simulates CPU load to trigger Horizontal Pod Autoscaler (HPA)
    result = 0
    for i in range(1, 500000):
        result += math.sqrt(i)
    return jsonify({"status": "CPU load generated", "sample": result}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
