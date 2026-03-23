from flask import Flask, render_template, request
import requests

import os
app = Flask(__name__, template_folder=os.path.dirname(os.path.abspath(__file__)))

API_KEY = "30a7a10a515e8af7967651554bea877a"

@app.route('/', methods=['GET', 'POST'])
def index():
    weather = None
    forecast_data = []
    city = None

    # 🔍 FIRST PRIORITY → USER SEARCH
    if request.method == 'POST':
        city = request.form['city']

    # 📍 SECOND → AUTO LOCATION
    else:
        lat = request.args.get('lat')
        lon = request.args.get('lon')

        if lat and lon:
            url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
            res = requests.get(url).json()
            city = res.get("name")

    # 🧠 IF CITY FOUND → FETCH DATA
    if city:
        # current weather
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        res = requests.get(url).json()

        # forecast
        forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
        forecast_res = requests.get(forecast_url).json()

        if res.get("cod") == 200:
            weather = {
                "city": city,
                "temp": res["main"]["temp"],
                "desc": res["weather"][0]["description"],
                "humidity": res["main"]["humidity"]
            }

        if forecast_res.get("cod") == "200":
            for i in range(0, 40, 8):
                day = forecast_res["list"][i]
                forecast_data.append({
                    "date": day["dt_txt"].split(" ")[0],
                    "temp": day["main"]["temp"]
                })

    return render_template('index.html', weather=weather, forecast=forecast_data)


if __name__ == '__main__':
    app.run(debug=True)