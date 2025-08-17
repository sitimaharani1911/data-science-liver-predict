import pickle
import numpy as np
import pandas as pd
import matplotlib

from flask import Flask, render_template, request

app = Flask(__name__)
page = 'index.html'

# Load the pre-trained model
with open('models/hist_gb1.pickle', 'rb') as model_file:
    clf = pickle.load(model_file)

@app.route("/")
def index():
    return render_template(page)

@app.route("/data", methods=['POST'])
def data():
    # Extracting form data
    age = request.form.get('age')
    gender = request.form.get('gender')
    total_bilirubin = request.form.get('total_bilirubin')
    direct_bilirubin = request.form.get('direct_bilirubin')
    alkaline_phosphotase = request.form.get('alkaline_phosphotase')
    alamine_aminotransferase = request.form.get('alamine_aminotransferase')
    aspartate_aminotransferase = request.form.get('aspartate_aminotransferase')
    total_proteins = request.form.get('total_proteins')
    albumin = request.form.get('albumin')
    albumin_and_globulin_ratio = request.form.get('albumin_and_globulin_ratio')

    # Creating a 2D array for prediction
    arr = [
        [age, gender, total_bilirubin, direct_bilirubin, alkaline_phosphotase,
        alamine_aminotransferase, aspartate_aminotransferase, total_proteins,
        albumin, albumin_and_globulin_ratio]
    ]

    # Making a prediction using the loaded model
    predict = clf.predict(arr)
    predict_str = "Abnormal Liver Function" if predict == 1 else "Normal Liver Function"

    # Rendering the result template with data
    return render_template('display.html',
                           age=age, gender=gender,
                           total_bilirubin=total_bilirubin,
                           direct_bilirubin=direct_bilirubin,
                           alkaline_phosphotase=alkaline_phosphotase,
                           alamine_aminotransferase=alamine_aminotransferase,
                           aspartate_aminotransferase=aspartate_aminotransferase,
                           total_proteins=total_proteins,
                           albumin=albumin,
                           albumin_and_globulin_ratio=albumin_and_globulin_ratio,
                           arr=arr,
                           predict=predict,
                           predict_str=predict_str
                           )

if __name__ == '__main__':
    app.run(debug=True)
