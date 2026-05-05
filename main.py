import requests
import datetime as dt
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY=os.getenv("API_KEY")
APP_ID=os.getenv("APP_ID")

BASE_URL=os.getenv("BASE_URL")

nutrition_headers = {
    "x-app-id":APP_ID,
    "x-app-key":API_KEY
}

nutrition_config = {
    "query": input("Tell me which exercise you did : ")
}

response = requests.post(url=f"{BASE_URL}/v1/nutrition/natural/exercise",headers=nutrition_headers,json=nutrition_config)
result = response.json()
print(result)

sheety_url = os.getenv("SHEETY_URL")

today = dt.datetime.now().strftime("%d/%m/%Y")
hour = time = dt.datetime.now().strftime("%H:%M:%S")

sheety_data = {
    "workout": {
        "date": today,
        "time": str(hour),
        "exercise": result["exercises"][0]["name"],
        "duration": result["exercises"][0]["duration_min"],
        "calories": result["exercises"][0]["nf_calories"]
    }
}

sheety_header = {
    "Authorization":os.getenv("SHEETY_TOKEN")
}

sheet_response = requests.post(url=sheety_url,json=sheety_data,headers=sheety_header)
print(sheet_response.json())
