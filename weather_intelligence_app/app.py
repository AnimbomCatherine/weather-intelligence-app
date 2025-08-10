from flask import Flask, render_template, request, jsonify
import requests
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta

# Load .env file
load_dotenv()

app = Flask(__name__)

API_KEY = "f03193c9c07ec8e1ff2df78f7758ad62"  # Replace with your actual API key

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_weather")
def get_weather():
    city = request.args.get("city")
    if not city:
        return jsonify({"error": "City name is required"}), 400

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code != 200 or "main" not in data:
            return jsonify({"error": data.get("message", "Failed to get weather")}), 400

        # Adjust local time using timezone offset from API (in seconds)
        timezone_offset = data["timezone"]
        utc_time = datetime.utcnow()
        local_time = utc_time + timedelta(seconds=timezone_offset)

        result = {
            "city": data["name"],
            "temp": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "wind": data["wind"]["speed"],
            "condition": data["weather"][0]["main"],
            "local_time": local_time.strftime("%H:%M:%S")
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
