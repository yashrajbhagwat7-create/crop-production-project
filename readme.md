# 🌾 Crop Yield Prediction Using Machine Learning

## 📌 Project Overview

Agriculture plays a major role in the Indian economy. Predicting crop yield accurately can help farmers, policymakers, and agricultural planners make better decisions regarding cultivation, cost management, and production planning.

This project builds a **Machine Learning model** that predicts **crop yield (Quintal per Hectare)** based on various factors such as crop type, state, and cultivation costs.

The model is trained using historical agricultural data and uses a **Random Forest Regressor** to estimate yield values.

---

## 🎯 Objective

The main objective of this project is to:

* Analyze agricultural production data
* Build a machine learning model to predict crop yield
* Understand how cultivation costs influence agricultural productivity
* Demonstrate a complete machine learning workflow

---

## 📊 Dataset

The dataset contains agricultural information related to crop cultivation in different states of India.

### Dataset Features

| Feature                     | Description                                          |
| --------------------------- | ---------------------------------------------------- |
| Crop                        | Name of the crop                                     |
| State                       | State where the crop is cultivated                   |
| Cost of Cultivation (A2+FL) | Cost incurred for cultivation per hectare            |
| Cost of Cultivation (C2)    | Total cultivation cost including additional expenses |
| Cost of Production (C2)     | Production cost per quintal                          |
| Yield                       | Crop yield measured in quintal per hectare           |

---

## ⚙️ Technologies Used

* Python
* Pandas
* Scikit-learn
* Matplotlib
* Jupyter Notebook

---

## 🧠 Machine Learning Model

The model used in this project is:

**Random Forest Regressor**

Reasons for choosing this model:

* Works well with tabular datasets
* Handles nonlinear relationships
* Reduces overfitting
* Provides feature importance analysis

---

## 🔄 Project Workflow

1. Data Collection
2. Data Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Encoding
5. Train-Test Split
6. Model Training
7. Prediction
8. Model Evaluation
9. Feature Importance Analysis
10. Model Saving

---

## 📈 Model Performance

Evaluation Metrics used:

**Mean Absolute Error (MAE)**
Average difference between predicted and actual yield values.

**R² Score**
Indicates how well the model explains variance in the dataset.

### Results

```
MAE: 35.63
R² Score: 0.916
```

The R² score of **0.91** indicates that the model explains **91% of the variation in crop yield**, demonstrating strong predictive capability.

---

## 📁 Project Structure

```
crop-production-prediction
│
├── data
│   └── datafile1.csv
│
├── notebook
│   └── crop_prediction.ipynb
│
├── models
│   └── crop_yield_model.pkl
│
├── report
│   └── project_report.md
│
└── README.md
```

---

## 🚀 How to Run the Project

1. Clone the repository

```
git clone https://github.com/yourusername/crop-production-prediction.git
```

2. Install required libraries

```
pip install pandas scikit-learn matplotlib
```

3. Open the notebook

```
jupyter notebook crop_prediction.ipynb
```

4. Run all cells to train the model and generate predictions.

---

## 📊 Feature Importance

The model identifies which factors influence crop yield the most.
Key influencing features include:

* Cost of Cultivation (C2)
* Cost of Production
* Cost of Cultivation (A2+FL)

These factors play a major role in determining agricultural productivity.

---

## 📚 Learnings

Through this project, the following concepts were learned:

* Data cleaning and preprocessing
* Feature encoding for machine learning
* Building regression models
* Model evaluation using MAE and R²
* Feature importance analysis
* End-to-end machine learning workflow

---

## 🔮 Future Improvements

Possible enhancements include:

* Using larger agricultural datasets
* Including weather and rainfall data
* Testing advanced models such as XGBoost
* Deploying the model as a web application

---

## 👨‍💻 Author

**Yashraj Bhagwat**

Machine Learning Internship Project
