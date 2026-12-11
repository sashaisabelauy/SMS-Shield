# SMS Shield
### An Explainable SMS Spam Screening and Risk Profiling System Using TF-IDF, Class-Weighted Logistic Regression, and Rule-Based Indicators

## 1. Project Overview

SMS Shield is a machine-learning-based application designed to screen SMS messages and classify them as **HAM (legitimate)** or **SPAM (potentially unwanted)**.

The system uses Term Frequency–Inverse Document Frequency (TF-IDF) to transform SMS messages into numerical features. These features are processed by a class-weighted Logistic Regression model to generate a classification and an estimated spam probability.

In addition to machine learning, SMS Shield incorporates rule-based indicators that identify selected message patterns, including urgency-related wording, sensitive-information requests, reward or prize-related wording, and the presence of web links.

The application also provides a screening profile based on the model's prediction and detected warning indicators to help users better interpret the screening results.

## 2. Project Objectives

The project aims to:

- Develop an SMS screening application using machine learning.
- Classify SMS messages as HAM or SPAM using TF-IDF and class-weighted Logistic Regression.
- Identify selected suspicious message patterns through rule-based indicators.
- Provide an estimated spam probability and an interpretable screening profile.
- Develop a user-friendly application using Streamlit.

## 3. Current Prototype Features

SMS Shield currently provides the following features:

- SMS message input and screening.
- Machine-learning-based HAM/SPAM classification.
- Estimated spam probability.
- Rule-based indicators for selected English, Filipino, and Cebuano message patterns.
- Detection of urgency-related wording.
- Detection of sensitive-information requests.
- Detection of reward or prize-related wording.
- Detection of web links.
- Screening profile based on model predictions and detected warning indicators.
- Explanation of screening results through a Streamlit-based user interface.

**Note:** Language coverage of the rule-based indicators should not be confused with the language coverage of the machine-learning model. The model was developed using the UCI SMS Spam Collection dataset, which is predominantly English-language data.

## 4. Technology Stack

The project uses the following technologies and tools:

- **Programming Language:** Python
- **Web Application Framework:** Streamlit
- **Data Processing:** Pandas
- **Machine Learning Library:** Scikit-learn
- **Text Feature Extraction:** TF-IDF Vectorization
- **Classification Algorithm:** Class-Weighted Logistic Regression
- **Additional Screening Mechanism:** Rule-Based Text Indicators

## 5. Dataset Description

The project uses the **SMS Spam Collection Dataset** from the UCI Machine Learning Repository.

The original dataset contains 5,572 SMS messages:

| Dataset Category | Number of Messages |
|---|---:|
| HAM | 4,825 |
| SPAM | 747 |
| **Total** | **5,572** |

During data preparation, 403 duplicate records were removed, resulting in a cleaned dataset containing 5,169 messages.

The cleaned dataset was divided into training and testing sets using an 80:20 stratified split.

| Dataset Partition | Number of Messages |
|---|---:|
| Training Set | 4,135 |
| Testing Set | 1,034 |
| **Total** | **5,169** |

The dataset provides the HAM and SPAM labels used for model development. These labels do not represent independently verified scam or fraud classifications.

**Dataset Source:** UCI Machine Learning Repository – SMS Spam Collection Dataset.

## 6. Model Development and Methodology

### 6.1 Text Preprocessing

The SMS messages underwent data preparation before model training. Duplicate records were removed, and the cleaned dataset was divided using stratified sampling to preserve the original class distribution.

### 6.2 TF-IDF Vectorization

Term Frequency–Inverse Document Frequency (TF-IDF) was used to convert SMS messages into numerical representations that could be processed by the machine learning model.

The resulting feature space contained 7,680 features.

### 6.3 Class-Weighted Logistic Regression

Logistic Regression was used as the classification algorithm.

To address the imbalance between HAM and SPAM messages, the model used class weighting through the `class_weight='balanced'` parameter.

The model was configured with:

- `class_weight='balanced'`
- `max_iter=1000`
- `random_state=42`

### 6.4 Rule-Based Indicators

In addition to machine learning, the system uses predefined rules to identify selected warning indicators:

1. **Urgency-related wording** – identifies language suggesting immediate action or pressure.
2. **Sensitive-information requests** – identifies references to passwords, OTPs, and personal information.
3. **Reward or prize-related wording** – identifies messages containing selected reward, prize, or winning expressions.
4. **Web link detection** – identifies the presence of web links for informational purposes.

The presence of a web link is displayed as an informational indicator and is not included in the warning-indicator count used for the screening profile.

### 6.5 Screening Profile

The system generates a heuristic screening profile using the model's prediction, estimated spam probability, and detected warning indicators.

The screening rules are:

| Screening Profile | Condition |
|---|---|
| High | Spam probability is at least 0.80, OR the message is predicted as SPAM with at least two warning indicators. |
| Elevated | Message is predicted as SPAM, OR spam probability is at least 0.50, OR at least one warning indicator is detected. |
| Lower | None of the High or Elevated conditions are satisfied. |

The screening profile is a heuristic interpretation of the model output and detected indicators. It is not a separately trained or independently validated security risk score.

## 7. Model Performance and Evaluation

The class-weighted Logistic Regression model was evaluated using the held-out testing dataset containing 1,034 SMS messages.

The model achieved the following results:

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 97.39% |
| SPAM Precision | 88% |
| SPAM Recall | 92% |
| SPAM F1-Score | 90% |

### Confusion Matrix

| Actual / Predicted | HAM | SPAM |
|---|---:|---:|
| HAM | 887 | 16 |
| SPAM | 11 | 120 |

The confusion matrix shows that:

- 887 HAM messages were correctly classified as HAM.
- 120 SPAM messages were correctly classified as SPAM.
- 16 HAM messages were incorrectly classified as SPAM (false positives).
- 11 SPAM messages were incorrectly classified as HAM (false negatives).

These results represent the model's performance on the project's held-out test dataset. They do not guarantee that every real-world spam message will be detected correctly.

## 8. Project Files and Repository Structure

The repository contains the following files:

| File | Description |
|---|---|
| `SMS_Shield_app.py` | Main Streamlit application source code. |
| `SMS_Shield_Final_Model_Training.ipynb` | Model training, testing, and evaluation notebook. |
| `logistic_regression_model_weighted.pkl` | Saved class-weighted Logistic Regression model. |
| `tfidf_vectorizer.pkl` | Saved TF-IDF vectorizer. |
| `cleaned_sms_dataset.csv` | Cleaned SMS dataset used for model development. |
| `requirements.txt` | Required Python libraries and dependencies. |
| `README.md` | Project documentation. |

## 9. Installation and Setup

Follow these instructions to run SMS Shield on your local computer.

### Prerequisites

Make sure the following are installed:

- Python
- Git (optional, if cloning the repository)
- A code editor such as Visual Studio Code

### Step 1. Clone the Repository

Open a terminal and execute:

```bash
git clone https://github.com/sashaisabelauy/SMS-Shield.git
```

### Step 2. Navigate to the Project Directory

```bash
cd SMS-Shield
```

If the downloaded repository contains a nested project folder, navigate into the folder containing `SMS_Shield_app.py`.

### Step 3. Install Dependencies

```bash
py -m pip install -r requirements.txt
```

Alternatively, on systems where the `python` command is configured:

```bash
python -m pip install -r requirements.txt
```

### Step 4. Run the Streamlit Application

On Windows:

```bash
py -m streamlit run SMS_Shield_app.py
```

Alternatively:

```bash
python -m streamlit run SMS_Shield_app.py
```

### Step 5. Open the Application

After executing the command, Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open the URL in your web browser to access the SMS Shield application.

**Important:** Keep the required model and vectorizer files in the expected project directory so the application can load them successfully.

## 10. Project Status

SMS Shield is a working academic prototype developed for the Intelligent Systems mini-project.

The current implementation integrates:

- A trained class-weighted Logistic Regression model.
- TF-IDF text vectorization.
- Rule-based message indicators.
- A heuristic screening profile.
- A Streamlit-based application interface.

The project demonstrates how machine learning and rule-based text analysis can be combined to support SMS spam screening and provide more interpretable results.

## 11. Limitations

The project has the following limitations:

1. **Dataset Representation:** The model was developed using the UCI SMS Spam Collection dataset, which may not fully represent current SMS messages received by Filipino users.

2. **Language Coverage:** The dataset is predominantly English-language data. Although selected Filipino and Cebuano expressions are included in the rule-based indicators, this does not establish equivalent machine-learning performance for those languages.

3. **Label Limitations:** The dataset contains HAM and SPAM labels, not independently verified scam or fraud labels.

4. **Rule-Based Limitations:** The rule-based indicators recognize selected predefined expressions and may not detect all variations, paraphrases, or context-dependent suspicious messages.

5. **Heuristic Screening Profile:** The screening profile is based on predefined conditions and has not been independently validated as a security risk score.

6. **Probability Interpretation:** The estimated spam probability is a model output and should not be interpreted as certainty that a message is fraudulent.

## 12. Future Improvements

Future development may include:

- Expanding the dataset with more recent and carefully labeled SMS messages.
- Improving Filipino, Cebuano, and Taglish language coverage.
- Testing the system with messages from different sources and communication contexts.
- Improving rule-based indicators to recognize more variations of suspicious wording.
- Evaluating alternative machine learning models and classification thresholds.
- Conducting further testing with diverse users and real-world SMS samples.

## 13. Disclaimer

SMS Shield is an academic prototype intended to support SMS spam screening.

Its classifications, estimated spam probabilities, detected warning indicators, and screening profiles should not be treated as definitive confirmation that a message is fraudulent or safe.

Users should independently verify suspicious messages through official communication channels and avoid sharing passwords, OTPs, or other sensitive information with untrusted sources.

## 14. Demonstration Video

The recorded demonstration presents the SMS Shield prototype, including:

- SMS message input.
- Machine-learning-based classification.
- Estimated spam probability.
- Rule-based indicator detection.
- Screening profile generation.
- Interpretation of screening results.

[Watch the SMS Shield Demonstration Video](https://drive.google.com/file/d/1rxjWtqRja_IvuEJg9o_4edeKKhzWMGy0/view?usp=sharing)

## 15. Source Code and Project Access

The complete implementation code, model training notebook, supporting files, and project documentation are available through the public GitHub repository.

**GitHub Repository:**  
https://github.com/sashaisabelauy/SMS-Shield

---
