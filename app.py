from flask import Flask, render_template, request
from predict import predict_accident
import pandas as pd

app = Flask(__name__)

# Load location database
locations = pd.read_csv("database/locations.csv")


# =========================
# Home
# =========================
@app.route("/")
def home():
    return render_template("index.html")


# =========================
# Dashboard
# =========================
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# =========================
# About
# =========================
@app.route("/about")
def about():
    return render_template("about.html")


# =========================
# Hotspot
# =========================
@app.route("/hotspot")
def hotspot():
    return render_template("hotspot.html")


# =========================
# Prediction
# =========================
@app.route("/prediction", methods=["GET", "POST"])
def prediction():

    result = None
    location = None

    if request.method == "POST":

        weather = request.form["weather"]
        road = request.form["road"]
        traffic = request.form["traffic"]
        speed = int(request.form["speed"])
        age = int(request.form["age"])
        time = request.form["time"]

        # AI Prediction
        result = predict_accident(
            weather,
            road,
            traffic,
            speed,
            age,
            time
        )

        # Find matching location from CSV
        match = locations[
            (locations["Weather"] == weather) &
            (locations["Road_Condition"] == road) &
            (locations["Traffic_Density"] == traffic) &
            (locations["Time_Period"] == time) &
            (locations["Severity"] == result)
        ]
        print(match)
        if not match.empty:

            row = match.iloc[0]

            location = {
                "state": row["State"],
                "city": row["City"],
                "weather": row["Weather"],
                "road": row["Road_Condition"],
                "traffic": row["Traffic_Density"],
                "lat": row["Latitude"],
                "lon": row["Longitude"],
                "prediction": row["Severity"]
            }

    return render_template(
        "prediction.html",
        prediction=result,
        location=location
    )


# =========================
# Search Location
# =========================
@app.route("/search", methods=["POST"])
def search():

    city = request.form["city"].strip()

    result = locations[
        locations["City"].str.lower() == city.lower()
    ]

    if result.empty:
        return render_template(
            "prediction.html",
            search_error="Location not found!"
        )

    row = result.iloc[0]

    location = {
        "state": row["State"],
        "city": row["City"],
        "weather": row["Weather"],
        "road": row["Road_Condition"],
        "traffic": row["Traffic_Density"],
        "lat": row["Latitude"],
        "lon": row["Longitude"],
        "prediction": row["Severity"]
    }

    return render_template(
        "prediction.html",
        location=location
    )


# =========================
# Run
# =========================
if __name__ == "__main__":
    app.run(debug=True)