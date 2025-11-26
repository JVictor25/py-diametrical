import requests
import os
from dotenv import load_dotenv

load_dotenv()

class AdafruitIO:
    def __init__(self, feed):
        self.username = os.getenv("ADAFRUIT_IO_USERNAME")
        self.key = os.getenv("ADAFRUIT_IO_KEY")
        self.base_url = f"https://io.adafruit.com/api/v2/{self.username}/feeds/{feed}/data"
        self.headers = {"X-AIO-Key": self.key, "Content-Type": "application/json"}

    def send_data(self, value):
        data = {"value": value}
        response = requests.post(self.base_url, json=data, headers=self.headers)
        return response.status_code == 200

    def read_data(self):
        response = requests.get(self.base_url, headers=self.headers)
        if response.status_code == 200:
            return response.json()["data"][0]["value"]
        return None
