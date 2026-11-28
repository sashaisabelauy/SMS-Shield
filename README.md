# SMS Shield

A machine-learning-based SMS spam screening prototype using TF-IDF and class-weighted Logistic Regression.

## Project Overview

SMS Shield is a prototype application designed to classify SMS messages as either **HAM (legitimate)** or **SPAM (potentially unwanted)** using machine learning.

The system uses text preprocessing and TF-IDF feature extraction to convert SMS messages into numerical features. A class-weighted Logistic Regression model then predicts the message category.

## Current Prototype Features

- SMS message input and screening
- Machine-learning-based HAM/SPAM classification
- Predicted spam probability
- Rule-based indicators for selected message patterns
- Streamlit-based user interface

## Technology Stack

- Python
- Streamlit
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Class-Weighted Logistic Regression

## Dataset

The project uses the SMS Spam Collection dataset from the UCI Machine Learning Repository.

The dataset contains labeled SMS messages categorized as HAM or SPAM. It was cleaned and prepared before model training and evaluation.

## Model Performance

The class-weighted Logistic Regression model achieved the following results on the held-out test dataset:

| Metric | Result |
|---|---:|
| Accuracy | 97.39% |
| SPAM Precision | 88% |
| SPAM Recall | 92% |
| SPAM F1-Score | 90% |

These results represent performance on the project's test dataset and do not guarantee that every real-world spam message will be detected correctly.

## Project Files

- `SMS_Shield_app.py` – Streamlit application source code
- `logistic_regression_model_weighted.pkl` – Trained class-weighted Logistic Regression model
- `tfidf_vectorizer.pkl` – Saved TF-IDF vectorizer
- `cleaned_sms_dataset.csv` – Cleaned SMS dataset
- `requirements.txt` – Required Python libraries

## How to Run the Application

1. Install Python.
2. Download or clone this repository.
3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit application:

   ```bash
   python -m streamlit run SMS_Shield_app.py
   ```

## Project Status

This repository contains the partially working prototype developed for the Intelligent Systems mini project.

## Disclaimer

SMS Shield is an academic prototype for SMS spam screening. Its predictions and probability scores are model estimates and should not be treated as confirmation that a message is fraudulent or safe.

## Demonstration Video

The recorded demonstration shows the current partially working SMS Shield prototype, including message input, spam classification, predicted spam probability, and rule-based indicators.

[Watch the SMS Shield Demo] https://drive.google.com/file/d/1rxjWtqRja_IvuEJg9o_4edeKKhzWMGy0/view?usp=sharing
