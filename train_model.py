import pandas as pd
import pickle
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# Load dataset (Replace thiiis with actual data)
data = {
'ph_level': [6.5, 7.0, 5.8, 6.2, 7.3, 6.8, 5.5, 6.0, 7.1, 5.9],
'moisture': [30, 40, 25, 35, 45, 32, 28,38,42,27],
'nitrogen': [10, 15, 8, 12, 18, 11, 7, 14, 16, 9],
'phosphorus': [20, 25, 18, 22, 30, 21, 17, 23, 27, 19],
'potassium': [30, 35, 28, 33, 40, 31, 26, 34, 38, 29],
'temperature': [25, 27, 22, 26, 28, 24, 21, 23, 29, 20],
'humidity': [60, 65, 55, 62, 70, 61, 50, 58, 68, 52],
'light_intensity': [300, 320, 290, 310, 330, 305, 285, 315, 325, 295],
'rainfall': [100, 120, 90, 110, 130, 105, 85, 115, 125, 95],
'recommendation': ['Fertilizer_A', 'Fertilizer_B', 'Fertilizer_A', 'Fertilizer_B', 'Fertilizer_C',
'Fertilizer_A', 'Fertilizer_A', 'Fertilizer_B', 'Fertilizer_A']

}

# convert to DataFrame
df = pd.DataFrame(data)

# Splitting features and target
x = df.drop(columns=['recommendation'])
y = df['recommendation']

# Split data into training and testing sets
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state-42)

# Train Logistic Regression model
model = LogisticsRegression(max_iter=200)
model.fit(x_train, y_train)

# Save the trained model
with open('fertilizer_model.pkl', 'wb') as f:
pickle.dump(model, f)
print("Model trained and saved as 'fertilizer_model.pkl'")