# LINEAR_REGRESSION
# Teen Mental Health Prediction using Machine Learning

## 📌 Project Overview
This project predicts whether a teenager is likely to face depression risk based on factors such as social media usage, sleep hours, stress level, anxiety level, and addiction level.

The project is built using:
- Python
- Machine Learning
- Logistic Regression
- Streamlit
- Scikit-learn

---

# 📂 Dataset
Dataset used from Kaggle:

- Teen Mental Health Dataset

Features include:
- Age
- Gender
- Social Media Usage
- Sleep Hours
- Stress Level
- Anxiety Level
- Addiction Level
- Academic Performance
- Physical Activity

Target Variable:
- `depression_label`
  - 0 → Low Depression Risk
  - 1 → High Depression Risk

---

# ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle
- GitHub

---

# 🧠 Machine Learning Workflow

```text
Data Collection
      ↓
Data Preprocessing
      ↓
Encoding Categorical Data
      ↓
Train-Test Split
      ↓
Model Training
      ↓
Prediction
      ↓
Model Evaluation
      ↓
Deployment
```

---

# 📊 Model Used

## Logistic Regression

Why Logistic Regression?
- Suitable for binary classification problems
- Predicts values as 0 or 1
- Simple and efficient algorithm
- Easy to interpret

---

# 📈 Model Evaluation Metrics

The following metrics were used:
- Accuracy Score
- Precision
- Recall
- F1 Score
- Confusion Matrix

---

# 🚀 Streamlit App

The project is deployed using Streamlit.

Run locally using:

```bash
streamlit run app.py
```

---

# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/Abhinav7301/LINEAR_REGRESSION.git
```

Move into project folder:

```bash
cd LINEAR_REGRESSION
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

# 📁 Project Structure

```text
LINEAR_REGRESSION/
│
├── app.py
├── model.pkl
├── requirements.txt
├── README.md
├── Teen_Mental_Health_Dataset.csv
├── train.ipynb
```

---

# 🎯 Future Improvements

- Add more ML models
- Improve UI design
- Add data visualization charts
- Deploy using Docker
- Hyperparameter tuning

---

# 📌 Author

## Abhinav

GitHub:
https://github.com/Abhinav7301

---

# ⭐ Conclusion

This project demonstrates an end-to-end Machine Learning workflow including:
- Data preprocessing
- Model building
- Model evaluation
- Streamlit deployment
- GitHub integration

It is useful for learning real-world ML project development and deployment.
