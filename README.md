# SMS Shield

**An Explainable SMS Spam Screening and Risk Profiling System Using TF-IDF, Class-Weighted Logistic Regression, and Rule-Based Indicators**

## Project Overview

SMS Shield is a machine-learning-based application developed to screen SMS messages and classify them as **HAM (legitimate)** or **SPAM (potentially unwanted)**.

The system uses Term Frequency–Inverse Document Frequency (TF-IDF) to transform SMS messages into numerical features. These features are processed by a class-weighted Logistic Regression model to generate a classification and an estimated spam probability.

In addition to machine learning, SMS Shield incorporates rule-based indicators that identify selected message patterns, including urgency-related wording, sensitive-information requests, reward or prize-related wording, and the presence of web links.

The application also provides a screening profile based on the model's output and detected warning indicators to help users interpret the results.

## Current Prototype Features

- SMS message input and screening
- Machine-learning-based HAM/SPAM classification
- Estimated spam probability
- Rule-based indicators for selected English, Filipino, and Cebuano message patterns
- Detection of urgency-related wording, sensitive-information wording, reward or prize wording, and web links
- Screening profile based on model predictions and detected warning indicators
- Explanation of the screening results
- Streamlit-based user interface

## Technology Stack

- Python
- Streamlit
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Class-Weighted Logistic Regression
- Rule-Based Text Indicators

## Dataset

The project uses the **SMS Spam Collection Dataset** from the UCI Machine Learning Repository.

The dataset contains SMS messages labeled as HAM or SPAM. It was cleaned and prepared before model training and evaluation. Duplicate records were removed, and the cleaned dataset was divided into training and testing sets using stratified sampling.

The dataset provides the labels used for model development. It does not contain independently verified scam or fraud labels.

## Model Performance

The class-weighted Logistic Regression model achieved the following results on the held-out test dataset:

| **Evaluation Metric** | **Result** |
| --------------------- | ---------- |
| Accuracy              | 97.39%     |
| SPAM Precision        | 88%        |
| SPAM Recall           | 92%        |
| SPAM F1-Score         | 90%        |

### Confusion Matrix

| **Actual / Predicted** | **HAM** | **SPAM** |
| ---------------------- | ------- | -------- |
| HAM                    | 887     | 16       |
| SPAM                   | 11      | 120      |

The model correctly classified 887 HAM messages and 120 SPAM messages. It also produced 16 false positives and 11 false negatives on the held-out test dataset.

These results represent performance on the project's test dataset and do not guarantee that every real-world spam message will be detected correctly.

## Project Files

- `SMS_Shield_app.py` – Streamlit application source code
- `SMS_Shield_Final_Model_Training.ipynb` – Model training, testing, and evaluation notebook
- `logistic_regression_model_weighted.pkl` – Trained class-weighted Logistic Regression model
- `tfidf_vectorizer.pkl` – Saved TF-IDF vectorizer
- `cleaned_sms_dataset.csv` – Cleaned SMS dataset
- `requirements.txt` – Required Python libraries
- `README.md` – Project documentation

## How to Run the Application

### 1. Install Python

Make sure Python is installed on your computer.

### 2. Download or Clone the Repository

Clone the repository using:

```bash
git clone https://github.com/sashaisabelauy/SMS-Shield.git
```

### 3. Open the Project Directory

```bash
cd SMS-Shield
```

### 4. Install the Required Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit Application

```bash
python -m streamlit run SMS_Shield_app.py
```

The application will open in your default web browser.

## Project Status

SMS Shield contains a working Streamlit prototype developed for the Intelligent Systems mini project. The current implementation integrates the trained machine learning model, TF-IDF vectorizer, rule-based message indicators, and screening profile.

## Limitations

- The model was trained using the SMS Spam Collection dataset, which may not fully represent current SMS messages received by Filipino users.
- The dataset contains HAM and SPAM labels, not independently verified scam or fraud labels.
- Rule-based indicators only recognize selected predefined English, Filipino, and Cebuano expressions.
- The screening profile is a heuristic interpretation and is not a separately trained or validated security score.
- The estimated spam probability is a model estimate and should not be interpreted as certainty.

## Disclaimer

SMS Shield is an academic prototype intended to support SMS spam screening. Its predictions, probability estimates, and detected indicators should not be treated as confirmation that a message is fraudulent or safe. Users should independently verify suspicious messages and avoid sharing sensitive information with untrusted sources.

## Demonstration Video

The recorded demonstration presents the SMS Shield prototype, including SMS message input, machine-learning classification, estimated spam probability, rule-based indicators, and screening profile.

[Watch the SMS Shield Demonstration Video](https://drive.google.com/file/d/1rxjWtqRja_IvuEJg9o_4edeKKhzWMGy0/view?usp=sharing)
