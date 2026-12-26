
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Sample training data for demonstration.
# Replace with a validated agricultural dataset for real use.

DATA = [
    [90, 42, 43, 6.5, 20, 80, 200, "rice"],
    [85, 58, 41, 6.2, 25, 82, 220, "rice"],
    [40, 72, 77, 6.8, 28, 65, 90, "maize"],
    [45, 65, 70, 6.5, 27, 60, 85, "maize"],
    [20, 60, 20, 6.0, 25, 55, 70, "chickpea"],
    [25, 65, 25, 7.0, 22, 50, 65, "chickpea"],
    [30, 40, 40, 6.5, 24, 70, 100, "cotton"],
    [35, 45, 35, 7.0, 26, 65, 95, "cotton"],
    [100, 20, 30, 6.0, 22, 75, 150, "jute"],
    [95, 25, 35, 6.2, 24, 80, 160, "jute"]
]

COLUMNS = [
    "N", "P", "K", "ph",
    "temperature", "humidity", "rainfall", "crop"
]

df = pd.DataFrame(DATA, columns=COLUMNS)

X = df.drop("crop", axis=1)
y = df["crop"]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)


def recommend_crop(
    nitrogen,
    phosphorus,
    potassium,
    ph,
    temperature,
    humidity,
    rainfall
):

    input_data = pd.DataFrame([{
        "N": nitrogen,
        "P": phosphorus,
        "K": potassium,
        "ph": ph,
        "temperature": temperature,
        "humidity": humidity,
        "rainfall": rainfall
    }])

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]

    confidence = max(probabilities) * 100

    return {
        "recommended_crop": prediction,
        "confidence": round(confidence, 2)
    }
