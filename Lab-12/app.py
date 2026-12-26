from flask import Flask, request
import joblib

app = Flask(__name__)
model = joblib.load("model.pkl")
fields = ["Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
          "Insulin", "BMI", "DiabetesPedigreeFunction", "Age"]

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        try:
            values = [float(request.form[f]) for f in fields]
        except:
            result = "Please enter numbers in all boxes."
        else:
            pred = model.predict([values])[0]
            result = "Diabetic" if pred == 1 else "Not Diabetic"
    boxes = "".join(f'{f}: <input name="{f}"><br><br>' for f in fields)
    return f"""<h2>Diabetes Prediction</h2>
    <form method="post">{boxes}<button>Predict</button></form>
    <h3>{result}</h3>"""

if __name__ == "__main__":
    app.run(debug=True)
