import requests
import datetime as dt
import os


BASE_URL = "https://app.100daysofpython.dev"
APP_ID = os.getenv('APP_ID')
API_KEY = os.getenv('API_KEY')
sheety_token = os.getenv('sheety_token')
nutrition_config = {
    "query":input("Enter your activity : ")
}

nutrition_headers = {
    "x-app-id":APP_ID,
    "x-app-key":API_KEY
}

response = requests.post(url=f"{BASE_URL}/v1/nutrition/natural/exercise",json=nutrition_config,headers=nutrition_headers)
print(response.json())
result = response.json()

google_spresd_sheet_api = "https://api.sheety.co/d146734ac41c5fbaf49e0f1b1881df64/myWorkouts/workouts"

today = dt.datetime.now().strftime("%d/%m/%Y")
time = dt.datetime.now().strftime("%H:%M:%S")

request_data = {
    "workout": {
        "Date": today,
        "Time": time,
        "Exercise": "running",
        "Duration": 30,
        "Calories": 360
    }
}

sheety_headers = {
    "Content-Type": "application/json",
    "Authorization":sheety_token
}

a_response = requests.post(
    url=google_spresd_sheet_api,
    json=request_data,
    headers=sheety_headers
)

print(a_response.text)
