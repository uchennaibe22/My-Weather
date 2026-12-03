# 🌦️ My Weather

A Flask web app that shows real-time weather for any city using the OpenWeatherMap API.

---

## ✨ Features
- Search for any city by name
- Displays the current temperature (°C) and weather conditions
- Clear error message when a city can't be found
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

---

## ⚙️ Run Locally
```bash
git clone https://github.com/uchennaibe22/My-Weather.git
cd My-Weather
pip install flask requests
python app.py
```
Then open http://127.0.0.1:5000 in your browser.

> You'll need a free API key from [OpenWeatherMap](https://openweathermap.org/api).

---

## 👤 Author
**Uchenna Ibe** · [LinkedIn](https://www.linkedin.com/in/uchenna-ibe)
