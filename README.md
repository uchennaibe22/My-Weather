# 🌦️ My Weather

A Flask web app that shows real-time weather for any city using the OpenWeatherMap API.

---

## ✨ Features
- Search for any city by name
- Displays the current temperature (°C) and weather conditions
- Clear error messages for unknown cities or a missing API key
- Simple interface built with HTML and CSS

---

## 🛠️ Tech Stack
- **Backend:** Python, Flask, Requests
- **Frontend:** HTML, CSS (Jinja templates)
- **API:** OpenWeatherMap Current Weather API

---

## 💻 How It Works
1. The user enters a city name in the form.
2. The Flask backend sends a request to the OpenWeatherMap API.
3. The JSON response is parsed and the city, temperature, and conditions are rendered on the page.

The API key is read from an environment variable, so it is never stored in the code.

---

## ⚙️ Run Locally
1. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api).
2. Clone the repo and install dependencies:
```bash
git clone https://github.com/uchennaibe22/My-Weather.git
cd My-Weather
pip install flask requests
```
3. Set your API key and start the app:
```bash
export OPENWEATHER_API_KEY="your_api_key_here"   # Windows: set OPENWEATHER_API_KEY=your_api_key_here
python app.py
```
4. Open http://127.0.0.1:5000 in your browser.

---

## 👤 Author
**Uchenna Ibe** · [LinkedIn](https://www.linkedin.com/in/uchenna-ibe)
