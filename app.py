import pandas as pd 
from flask import Flask, request, jsonify
from pymongo import MongoClient
from flask_cors import CORS
from bson.json_util import dumps

app = Flask(__name__)
CORS(app) # This allows your browser to talk to the Flask server

# MongoDB Connection

client = MongoClient("mongodb://localhost:27017/")
db = client["csv_database"]
collection = db["data_rows"]

# API Route: Upload CSV
@app.route('/api/upload', methods=['POST'])
def upload_csv():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    
    try:
        # Read the CSV using Pandas
        df = pd.read_csv('hello.csv')
        
        # Convert data to dictionary format for Mongo
        data_dict = df.to_dict(orient='records')
        
        # Insert into Database
        if data_dict:
            collection.insert_many(data_dict)
            
        return jsonify({"message": f"Success! {len(data_dict)} rows uploaded."}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# API Route: Get Data for UI
@app.route('/api/data', methods=['GET'])
def get_data():
    try:
        # Fetch all records from Mongo
        data = list(collection.find())
        # Use dumps to handle MongoDB-specific IDs
        return dumps(data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Flask server starting on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
