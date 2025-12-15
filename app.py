from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("model/breast_cancer_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    # Collect input values from form
    input_features = []
    for i in range(30):
        value = float(request.form[f"feature{i}"])
        input_features.append(value)

    prediction = model.predict([input_features])[0]

    if prediction == 1:
        result = "Benign (No Cancer Detected)"
    else:
        result = "Malignant (Cancer Detected)"

    return render_template("result.html", prediction=result)

@app.route("/metrics")
def metrics():
    return render_template("metrics.html")


if __name__ == "__main__":
    app.run(debug=True)
