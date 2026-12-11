import joblib
import pandas as pd

# Load model and encoders
model = joblib.load("models/accident_model.pkl")
encoders = joblib.load("models/label_encoders.pkl")
severity_encoder = joblib.load("models/severity_encoder.pkl")


def predict_accident(weather, road, traffic, speed, age, time):

    weather = encoders["Weather"].transform([weather])[0]
    road = encoders["Road_Condition"].transform([road])[0]
    traffic = encoders["Traffic_Density"].transform([traffic])[0]
    time = encoders["Time_Period"].transform([time])[0]

    sample = pd.DataFrame([{
        "Weather": weather,
        "Road_Condition": road,
        "Traffic_Density": traffic,
        "Vehicle_Speed": speed,
        "Driver_Age": age,
        "Time_Period": time
    }])

    prediction = model.predict(sample)[0]

    result = severity_encoder.inverse_transform([prediction])[0]

    return result


if __name__ == "__main__":

    result = predict_accident(
        "Rain",
        "Wet",
        "High",
        90,
        25,
        "Night"
    )

    print("Prediction:", result)