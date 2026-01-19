# Student Performance Prediction System

This project predicts a student's performance index based on academic and lifestyle factors such as hours studied, sleep duration, sample question papers solved, extracurricular activities, and focus/stress levels.

The goal of this project is to demonstrate an end-to-end machine learning workflow, from data analysis to model deployment using a simple web interface.

---

## Project Features

- Data cleaning and exploratory data analysis using Pandas
- Data visualization using Matplotlib
- Machine learning model trained using Linear Regression
- Model evaluation using RMSE and R² score
- Flask-based web application for performance prediction
- Rule-based personalized feedback generation

---

## Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- HTML

---


## Project Structure
```
student-performance-project/
├── app/
│ ├── app.py
│ └── templates/
│ └── index.html
├── model/
│ └── student_model.pkl
├── data/
│ └── student_data.xlsx
├── src/
│ └── train_model.py
├── requirements.txt
└── README.md
```

---

## How to Run the Project

1. Clone the repository
2. Install required dependencies:
```
pip install -r requirements.txt
```
3. Run the Flask application:
```
python app/app.py
```

Open your browser and go to:
```
http://127.0.0.1:5000/
```

---

## Machine Learning Model

The model is trained using Linear Regression on student performance data. It takes multiple input features related to study habits and predicts a numerical performance index.

The model is evaluated using:
- Root Mean Squared Error (RMSE)
- R² Score

---

## Notes

This project focuses on understanding the complete machine learning pipeline and basic model deployment. It is intended as a learning project.

Future improvements may include model comparison, improved UI, and more advanced feedback mechanisms.