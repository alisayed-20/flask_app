from flask import Flask, request, jsonify
from pymongo import MongoClient
import os

app = Flask(__name__)

# Mongo connection
mongo_host = os.getenv("MONGO_HOST", "mongo-db")
client = MongoClient(f"mongodb://{mongo_host}:27017/")
db = client['labdb']
collection = db['data']

@app.route('/')
def home():
    return "Mongo Lab is running"

@app.route('/data', methods=['POST'])
def insert_data():
    data = request.get_json()
    collection.insert_one(data)
    return jsonify({"message": "Data inserted"}), 201

@app.route('/data', methods=['GET'])
def get_data():
    results = list(collection.find({}, {"_id": 0}))
    return jsonify(results), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
