import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys
from sklearn.metrics import mean_squared_error

# 1. PATH SETUP: Ensures the script can find your 'src' folder
# ----------------------------------------------------
project_root = os.path.abspath(os.path.dirname(__file__))
sys.path.append(project_root)


from src.data_loader import get_stock_data
from src.preprocessing import add_features
from src.models import train_linear_model, save_model, load_model 


# 2. CACHED FUNCTIONS: Load data and model efficiently
# ----------------------------------------------------
@st.cache_data
def load_data_and_features(ticker, start_date, end_date):
    """Loads stock data and adds features from src files."""
    try:
        df = get_stock_data(ticker, start=start_date, end=end_date)
        df = add_features(df)
        return df
    except Exception as e:
        st.error(f"Failed to load data or features: {e}")
        return None

# Caching the model load function avoids reloading the file every rerun
@st.cache_resource
def load_trained_model(ticker):
    """Loads the trained linear model and associated test data (X_test, y_test)."""
    
    model_path = os.path.join(project_root, 'saved_models', 'linear_model.pkl')
    
    df_temp = load_data_and_features(ticker, "2020-01-01", "2023-01-01")
    if df_temp is None:
        return None, None, None

   
    model_loaded = load_model(model_path)
    _, X_test, y_test = train_linear_model(df_temp, save_model=False) 
    
    return model_loaded, X_test, y_test

# 3. STREAMLIT APP LAYOUT
# ----------------------------------------------------
st.title("📈 Stock Price Predictor - Linear Regression")
st.markdown("Visualize the performance of a saved Linear Regression model.")

# --- Sidebar Inputs ---
st.sidebar.header("Configuration")
ticker = st.sidebar.selectbox("Select Stock Ticker (used for train/test data generation)", ["AAPL", "MSFT", "GOOG"], index=0)
start_date = "2020-01-01"
end_date = "2023-01-01"


# --- Load Resources ---
model, X_test, y_test = load_trained_model(ticker)
df = load_data_and_features(ticker, start_date, end_date)

if model is None or X_test is None or y_test is None:
    st.error("Cannot proceed. Model or data failed to load. Check your `load_trained_model` logic and file paths.")
    st.stop()


# --- Prediction and Results Generation ---
try:
    
    y_pred = model.predict(X_test)
    
    test_indices = X_test.index
    results = pd.DataFrame({
        'Date': df.loc[test_indices, 'Date'],
        'Actual_Close': y_test.values.ravel(), 
        'Predicted_Close': y_pred.ravel() 
    })
    results['Date'] = pd.to_datetime(results['Date'])

except Exception as e:
    st.error(f"Error making predictions or creating results DataFrame: {e}")
    st.stop()


# --- Display Metrics ---
st.subheader("Model Performance")
mse = mean_squared_error(results['Actual_Close'], results['Predicted_Close'])
st.metric(label="Mean Squared Error (MSE)", value=f"{mse:,.2f}")


# --- Display Plot ---
st.subheader(f"Prediction Plot for {ticker} (Test Set)")

fig, ax = plt.subplots(figsize=(12,6))
ax.plot(results['Date'], results['Actual_Close'], label='Actual Close', color='blue')
ax.plot(results['Date'], results['Predicted_Close'], label='Predicted Close', color='red')
ax.set_title(f"Linear Regression Predictions vs Actual ({ticker})")
ax.set_xlabel("Date")
ax.set_ylabel("Price ($)")
ax.legend()
ax.grid(True)

# Display the plot in Streamlit
st.pyplot(fig)


# --- Display Data Table ---
st.subheader("Results Data (First 10 Rows)")
st.dataframe(results.head(10))