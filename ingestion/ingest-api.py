import requests
import json
from datetime import datetime

API_URL = "https://jsonplaceholder.typicode.com/posts"

def fetch_data():
    response = requests.get(API_URL)
    return response.json()

def save_data(data):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"data/raw/data_{timestamp}.json"
    
    with open(file_name, "w") as f:
        json.dump(data, f)

if __name__ == "__main__":
    data = fetch_data()
    save_data(data)
    print("Data ingestion completed")