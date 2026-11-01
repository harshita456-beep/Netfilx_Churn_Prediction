# Netflix Churn Prediction

This project uses machine learning to predict whether a Netflix customer is likely to continue their subscription or churn. It uses customer details and viewing behaviour to make predictions through a simple Streamlit web application.

## About the Project

The idea behind this project was to understand how customer information and viewing habits can help predict churn. I built a machine learning pipeline and connected it to a Streamlit application so users can enter customer details and get a prediction.

## Features

- Predicts whether a customer is likely to churn.
- Takes customer details and viewing habits as input.
- Displays the predicted likelihood of churning or staying.
- Provides a simple interface built with Streamlit.

## Features Used

The application uses details such as:

- Age and gender
- Subscription type
- Watch hours and average daily watch time
- Days since last login
- Region and device
- Payment method
- Number of profiles
- Favourite genre

## Tech Stack

- Python
- Pandas and NumPy
- Scikit-learn
- Streamlit
- Joblib

## How It Works

1. Customer data is prepared for the machine learning model.
2. A trained pipeline processes the input features.
3. The model predicts whether the customer is likely to churn.
4. The Streamlit application displays the prediction and estimated probabilities.

## Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/harshita456-beep/Netfilx_Churn_Prediction.git
cd Netfilx_Churn_Prediction
```

**2. Install the dependencies**

```bash
pip install streamlit pandas numpy scikit-learn joblib
```

**3. Run the application**

```bash
streamlit run app.py
```

Make sure `churn_pipeline.pkl` is available in the expected location before running the application.

## Project Structure

```text
Netfilx_Churn_Prediction/
├── app.py
├── churn_pipeline.pkl
├── Notebooks/
├── data/
├── report.html
└── README.md
```

## Future Improvements

- Compare different machine learning models.
- Analyse which features contribute most to churn.
- Add visualisations to explore customer behaviour.
- Improve the model through hyperparameter tuning.

## Author

**Harshita Gugale**

[GitHub Profile](https://github.com/harshita456-beep)
