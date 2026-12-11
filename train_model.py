import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# -----------------------------
# Load Dataset
# -----------------------------
dataset_path = "dataset/traffic_accident_dataset.csv"

data = pd.read_csv(dataset_path)

print("Dataset Loaded Successfully")
print(data.head())

# -----------------------------
# Encode Categorical Columns
# -----------------------------
encoders = {}

categorical_columns = [
    "Weather",
    "Road_Condition",
    "Traffic_Density",
    "Time_Period"
]

for column in categorical_columns:
    encoder = LabelEncoder()
    data[column] = encoder.fit_transform(data[column])
    encoders[column] = encoder

severity_encoder = LabelEncoder()
data["Severity"] = severity_encoder.fit_transform(data["Severity"])

# -----------------------------
# Features and Target
# -----------------------------
X = data.drop("Severity", axis=1)
y = data["Severity"]

# -----------------------------
# Train Model
# -----------------------------
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

print("Model Trained Successfully")

# -----------------------------
# Create Models Folder
# -----------------------------
os.makedirs("models", exist_ok=True)

# -----------------------------
# Save Model
# -----------------------------
joblib.dump(model, "models/accident_model.pkl")

joblib.dump(encoders, "models/label_encoders.pkl")

joblib.dump(severity_encoder, "models/severity_encoder.pkl")

print("Model Saved Successfully")