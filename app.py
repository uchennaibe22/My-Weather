import os

import requests
from flask import Flask, render_template, request

app = Flask(__name__)

# The API key is read from an environment variable so it is never committed to GitHub.
API_KEY = os.environ.get("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


@app.route("/", methods=["GET", "POST"])
def home():
    weather = None
    message = None

    if request.method == "POST":
        city = request.form.get("city", "").strip()

        if not API_KEY:
            message = "Missing API key. Set the OPENWEATHER_API_KEY environment variable."
        elif not city:
            message = "Please enter a city name."
        else:
            try:
                response = requests.get(
                    BASE_URL,
                    params={"q": city, "appid": API_KEY, "units": "metric"},
                    timeout=10,
                )
                data = response.json()

                if response.status_code == 200 and "main" in data:
                    weather = {
                        "city": data["name"],
                        "temp": data["main"]["temp"],
                        "desc": data["weather"][0]["description"].title(),
                    }
                else:
                    message = "City not found or invalid response."
            except requests.RequestException as e:
                message = f"Error: {e}"

    return render_template("index.html", weather=weather, message=message)


if __name__ == "__main__":
    app.run(debug=True)
