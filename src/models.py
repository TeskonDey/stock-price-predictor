import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import joblib

def train_linear_model(df, target='Close', features=['MA10', 'MA50', 'Return'], save_model=False):
    # Split data into features and target
    X = df[features]
    y = df[target]

    # Train-test split (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

    # Create and train model
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Predict on test set
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    print(f"Mean Squared Error: {mse:.2f}")

    return model, X_test, y_test

def save_model(model, filename='saved_models/linear_model.pkl'):
    """Save the trained model to a file"""
    joblib.dump(model, filename)

def load_model(filename='saved_models/linear_model.pkl'):
    """Load a trained model from a file"""
    return joblib.load(filename)
