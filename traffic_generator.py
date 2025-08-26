# traffic_generator.py

import requests
import time
import random

# The URL of the endpoint we want to hit
URL = "http://localhost:8000/process"

print("Starting traffic generator...")
print(f"Sending requests to {URL}")

while True:
    try:
        # Send a GET request to the URL
        response = requests.get(URL)
        
        # Check if the request was successful
        if response.status_code == 200:
            print(f"Request successful: {response.json()}")
        else:
            print(f"Request failed with status code: {response.status_code}")

    except requests.exceptions.ConnectionError as e:
        print(f"Connection error: {e}")
        print("Is the service running?")

    # Wait for a random interval between 1 and 3 seconds before the next request
    sleep_time = random.uniform(1, 3)
    time.sleep(sleep_time)

