# 📈 Stock Price Predictor

A machine learning-based **Stock Price Predictor** built with Python, Streamlit, Pandas, Scikit-learn, Matplotlib, and yfinance.

The application uses a trained **Linear Regression model** to compare actual stock closing prices with predicted closing prices and visualize model performance through an interactive Streamlit interface.

## 🚀 Project Overview

This project demonstrates an end-to-end machine learning workflow for stock price prediction:

1. Download historical stock market data.
2. Preprocess the data and generate features.
3. Train a Linear Regression model.
4. Save the trained model.
5. Load the saved model through the Streamlit application.
6. Generate predictions on test data.
7. Calculate Mean Squared Error (MSE).
8. Visualize actual vs predicted stock prices.

The Streamlit application currently supports:

- **Apple (AAPL)**
- **Microsoft (MSFT)**
- **Google (GOOG)**

The application uses historical data from **January 1, 2020 to January 1, 2023** for its train/test data generation.

---

## 🛠️ Technologies Used

- **Python**
- **Streamlit** – Web application interface
- **Pandas** – Data manipulation
- **NumPy** – Numerical processing
- **Scikit-learn** – Machine learning and evaluation
- **Matplotlib** – Data visualization
- **yfinance** – Historical stock market data
- **Joblib/Pickle** – Model persistence

---

## 📂 Project Structure

```text
stock-price-predictor/
│
├── app.py
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   └── models.py
│
├── saved_models/
│   └── linear_model.pkl
│
├── 01_data_exploration.ipynb
├── 02_model_training.ipynb
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd stock-price-predictor
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If `yfinance` is missing, install it separately:

```bash
python -m pip install yfinance
```

---

## 📦 Required Libraries

You can create a `requirements.txt` file containing:

```text
streamlit
pandas
numpy
matplotlib
scikit-learn
yfinance
joblib
```

---

## ▶️ Running the Application

From the project root directory, run:

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📊 Application Features

### Stock Selection

The sidebar allows the user to select one of the available stock tickers:

```text
AAPL
MSFT
GOOG
```

The ticker selection is implemented using a Streamlit select box.

### Historical Data

The application loads historical stock data and applies the project's preprocessing/feature engineering pipeline before prediction.

### Linear Regression Prediction

The application loads the saved Linear Regression model and generates predictions using the test dataset.

### Model Performance

The model is evaluated using **Mean Squared Error (MSE)**:

```text
MSE = Mean((Actual Price - Predicted Price)²)
```

The resulting MSE is displayed in the Streamlit application.

### Prediction Visualization

The application generates a plot comparing:

- Actual closing price
- Predicted closing price

This makes it easier to visually evaluate how closely the Linear Regression model follows the actual stock prices.

### Results Table

The application also displays the first 10 rows containing:

- Date
- Actual Close
- Predicted Close



---

## 🧠 Machine Learning Workflow

```text
Historical Stock Data
        ↓
Data Loading
        ↓
Feature Engineering
        ↓
Train/Test Split
        ↓
Linear Regression
        ↓
Saved Model
        ↓
Model Prediction
        ↓
MSE Evaluation
        ↓
Actual vs Predicted Visualization
```

---

## 📓 Jupyter Notebooks

### `01_data_exploration.ipynb`

This notebook is intended for exploring and understanding the stock-market dataset before model development.

### `02_model_training.ipynb`

This notebook is intended for training the machine learning model and preparing the saved model used by the Streamlit application.

---

## 💾 Saved Model

The application expects the trained model at:

```text
saved_models/linear_model.pkl
```

The Streamlit application loads this saved model before generating predictions.

Make sure the file exists in the expected directory.

---

## 🔧 Troubleshooting

### `ModuleNotFoundError: No module named 'yfinance'`

Install yfinance:

```bash
python -m pip install yfinance
```

### Streamlit command not found

Install Streamlit:

```bash
python -m pip install streamlit
```

Then run:

```bash
python -m streamlit run app.py
```

### Model file not found

Check that the following file exists:

```text
saved_models/linear_model.pkl
```

Also verify that the path used by `app.py` matches your project structure.

---

## ⚠️ Disclaimer

This project is created for **educational and demonstration purposes only**.

Stock-market prices are affected by many factors and can be highly unpredictable. Predictions generated by a Linear Regression model should **not be considered financial advice or a guarantee of future stock performance**.

---

## 👨‍💻 Author

**Satwik Kumar Sahu**

Machine Learning / Data Science Project

---

## 📜 License

This project is intended for educational purposes. You may modify and extend it for your own learning and experimentation.
