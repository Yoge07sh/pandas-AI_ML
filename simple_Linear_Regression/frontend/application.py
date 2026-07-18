from flask import Flask, render_template, request
import pandas as pd
import pickle

app = Flask(__name__)

model = pickle.load(open("placement.pkl", "rb"))

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def doPredict():
    cgpa = float(request.form.get('cgpa'))

    result = model.predict(pd.DataFrame([[cgpa]], columns=['cgpa']))

    salary = round(result[0], 2)

    return render_template("index.html", prediction=salary)

if __name__ == "__main__":
    app.run(debug=True)