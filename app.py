from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None
    if request.method == 'POST':
        city = request.form['city']
        # ✅ Read API key securely from environment variable
        api_key = os.environ.get("API_KEY")
        if not api_key:
            return "Error: API key not set in Render Environment Variables."

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        weather_data = response.json()
    return render_template('index.html', data=weather_data)

if __name__ == '__main__':
    # ✅ host='0.0.0.0' allows Render to access your app
    app.run(host='0.0.0.0', port=5000)
