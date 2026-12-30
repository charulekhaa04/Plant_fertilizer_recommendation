import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import pickle
from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector
import numpy as np

# Sample data (Replace with actual dataset)
data = {
    'ph_level': [6.5, 7.0, 5.8, 6.2, 7.3],
    'moisture': [30, 40, 25, 35, 45],
    'nitrogen': [10, 15, 8, 12, 18],
    'phosphorus': [20, 25, 18, 22, 30],
    'potassium': [30, 35, 28, 33, 40],
    'temperature': [25, 27, 22, 26, 28],
    'humidity': [60, 65, 55, 62, 70],
    'light_intensity': [300, 320, 290, 310, 330],
    'rainfall': [100, 120, 90, 110, 130],
    'recommendation': ['Fertilizer_A', 'Fertilizer_B', 'Fertilizer_A', 'Fertilizer_B', 'Fertilizer_C']
}

df = pd.DataFrame(data)
X = df.drop(columns=['recommendation'])
y = df['recommendation']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

with open('fertilizer_model.pkl', 'wb') as f:
    pickle.dump(model, f)

app = Flask(__name__)
app.secret_key = 'your_secret_key'

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="charu@29112004",
        database="fertilizer_db"
    )

with open('fertilizer_model.pkl', 'rb') as f:
    model = pickle.load(f)

@app.route('/')
def home():
    if 'logged_in' in session and session['logged_in']:
        return render_template('index.html')
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == "user" and password == "password123":
            session['logged_in'] = True
            return redirect(url_for('home'))
        else:
            return "Invalid credentials, please try again."
    return render_template('login.html')

@app.route('/recommend_fertilizer', methods=['POST'])
def recommend_fertilizer():
    if 'logged_in' not in session or not session['logged_in']:
        return redirect(url_for('login'))
   
    ph_level = float(request.form['ph_level'])
    moisture = float(request.form['moisture'])
    nitrogen = float(request.form['nitrogen'])
    phosphorus = float(request.form['phosphorus'])
    potassium = float(request.form['potassium'])
    temperature = float(request.form['temperature'])
    humidity = float(request.form['humidity'])
    light_intensity = float(request.form['light_intensity'])
    rainfall = float(request.form['rainfall'])
    crop_type = request.form['crop_type']
    soil_type = request.form['soil_type']
   
    features = np.array([[ph_level, moisture, nitrogen, phosphorus, potassium, temperature, humidity, light_intensity, rainfall]])
    recommendation = model.predict(features)[0]
   
    fertilizer_details = {
        'Fertilizer_A': {
            'type': 'NPK 10-10-10',
            'quantity': '50kg/ha',
            'frequency': 'Every 2 weeks',
            'instructions': 'Mix with soil evenly and water thoroughly.',
            'benefits': 'Improves plant growth and enhances root development.'
        },
        'Fertilizer_B': {
            'type': 'Urea',
            'quantity': '40kg/ha',
            'frequency': 'Once a month',
            'instructions': 'Apply near roots and cover lightly with soil.',
            'benefits': 'Boosts nitrogen levels for leafy growth.'
        },
        'Fertilizer_C': {
            'type': 'Compost',
            'quantity': '30kg/ha',
            'frequency': 'Every 3 weeks',
            'instructions': 'Spread evenly around plants and mix with topsoil.',
            'benefits': 'Improves soil structure and microbial activity.'
        }
    }
   
    details = fertilizer_details.get(recommendation, {})
   
    db = connect_db()
    cursor = db.cursor()
    query = """INSERT INTO fertilizer_recommendations
               (soil_type, ph_level, moisture, nitrogen, phosphorus, potassium, temperature, humidity, light_intensity,
                rainfall, crop_type, recommendation, quantity, frequency, instructions, benefits)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
    cursor.execute(query, (soil_type, ph_level, moisture, nitrogen, phosphorus, potassium, temperature, humidity, light_intensity,
                           rainfall, crop_type, recommendation, details['quantity'], details['frequency'],
                           details['instructions'], details['benefits']))
    db.commit()
    db.close()
   
    return render_template('recommendation.html', recommendation=details)

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))

if __name__ == "__main__":
    app.run(debug=True)