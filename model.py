import pandas as pd
import numpy as np
from tensorflow import keras
from sklearn.model_selection import train_test_split

# Load data
data = pd.read_csv("appointments.csv")

X = data[['customers', 'hour', 'day']]
y = data['waiting_time']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Model
model = keras.Sequential([
    keras.layers.Dense(10, activation='relu', input_shape=(3,)),
    keras.layers.Dense(8, activation='relu'),
    keras.layers.Dense(1)
])

model.compile(optimizer='adam', loss='mse')

# Train
model.fit(X_train, y_train, epochs=100, verbose=0)

# Save model
model.save("model.h5")

print("Model Trained and Saved!")