import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    response = requests.get(f"{BASE_URL}/health")
    print(f"Health Check: {response.status_code} - {response.json()}")

def test_get_records():
    response = requests.get(f"{BASE_URL}/records")
    print(f"Get Records: {response.status_code} - {len(response.json())} messages")

def test_post_record(title, payload, sender):
    data = {"title": title, "payload": payload, "sender": sender}
    response = requests.post(f"{BASE_URL}/records", json=data)
    print(f"Post Record: {response.status_code} - {response.json()}")

if __name__ == "__main__":
    print("Starting API Tests...")
    test_health()
    test_get_records()
    test_post_record("Python Test", {"text": "Automated test!"}, "User")
    test_get_records()  # Check after post
    print("Tests completed!")