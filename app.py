from flask import Flask, jsonify

app = Flask(__name__)

# Homepage
@app.route("/")
def home():
    return "<h1>Weather App is running!</h1><p>Go to <a href='/weather'>/weather</a> to see the weather info.</p>"

# Weather API route
@app.route("/weather")
def get_weather():
    # Hardcoded fake data for simplicity
    return jsonify({
        "city": "San Francisco",
        "temperature": "20°C",
        "condition": "Sunny"
    })

if __name__ == "__main__":
    app.run(port=5002, debug=True)
