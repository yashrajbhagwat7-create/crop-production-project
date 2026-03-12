# Machine Learning Internship Project Report

## Prediction of Agriculture Crop Production in India

### 1. Introduction

Agriculture plays a vital role in the Indian economy and provides livelihood to a large portion of the population. Efficient agricultural planning requires understanding the factors that influence crop yield and production. With the advancement of data science and machine learning, it is possible to analyze agricultural datasets and build predictive models that help estimate crop yield based on various factors.

This project focuses on developing a machine learning model that predicts crop yield using cultivation cost and crop-related information. Such predictions can help farmers, policymakers, and agricultural planners make better decisions regarding crop production and resource allocation.

---

## About the Company – UCT (UniConverge Technologies) and The IoT Academy

UCT (UniConverge Technologies Pvt. Ltd.) is a technology-driven company focused on developing solutions in emerging fields such as Artificial Intelligence, Internet of Things (IoT), Data Analytics, Machine Learning, and Industrial Automation. The company works on innovative Industry 4.0 technologies including predictive maintenance systems, smart automation, cloud computing solutions, and data-driven applications for various industries. ([www.slideshare.net][1])

Under UCT, **The IoT Academy** operates as an educational and training platform that provides professional training programs, certification courses, and internship opportunities in advanced technologies such as Data Science, Machine Learning, Artificial Intelligence, Python Programming, Embedded Systems, and Industrial IoT. The institute is headquartered in Sector 62, Noida, India and was established in 2017 with the aim of bridging the gap between academic knowledge and industry requirements. ([Collegedunia][2])

The IoT Academy offers both online and offline learning programs for students, working professionals, and technology enthusiasts. These programs focus on practical learning through real-world projects, industrial exposure, and mentorship from industry experts. The organization also provides placement assistance, resume building sessions, and mock interviews to help learners secure jobs in the technology industry. ([theiotacademy][3])

Through its training programs and internships, UCT and The IoT Academy aim to develop skilled professionals who can contribute to emerging technological domains such as artificial intelligence, machine learning, IoT systems, and smart automation. These initiatives provide students with hands-on experience in solving real-world problems using modern data science and machine learning techniques.

This project on **Agriculture Crop Production Prediction using Machine Learning** was undertaken as part of the internship program provided by UCT through The IoT Academy, enabling students to apply machine learning concepts to real-world datasets and gain practical experience in data-driven problem solving.

[1]: https://www.slideshare.net/slideshow/the-iot-academylpwanlora/232662086?utm_source=chatgpt.com "The iot academy_lpwan_lora | PDF"
[2]: https://collegedunia.com/institute/10234-the-iot-academy-noida?utm_source=chatgpt.com "The IoT Academy Noida: Reviews, Address, Fees, Courses"
[3]: https://www.theiotacademy.co/our-placements?utm_source=chatgpt.com "Job Placement After Certification Courses"

---

### 2. Problem Statement

The goal of this project is to build a machine learning model that can predict **crop yield (Quintal per Hectare)** based on various agricultural factors such as:

* Crop type
* State of cultivation
* Cost of cultivation
* Cost of production

Accurate prediction of crop yield can help improve agricultural productivity and planning.

---

### 3. Dataset Description

The dataset used in this project contains information about agricultural crops and their cultivation costs in different states of India.

**Dataset Features**

| Column Name                 | Description                                         |
| --------------------------- | --------------------------------------------------- |
| Crop                        | Name of the crop being cultivated                   |
| State                       | State where the crop is grown                       |
| Cost of Cultivation (A2+FL) | Cost incurred for cultivation per hectare           |
| Cost of Cultivation (C2)    | Total cost including land rental and other expenses |
| Cost of Production (C2)     | Production cost per quintal                         |
| Yield                       | Crop yield measured in quintals per hectare         |

The dataset provides insights into how production costs and location influence crop yield.

---

### 4. Data Preprocessing

Before training the machine learning model, several preprocessing steps were performed:

1. **Data Loading**

   * The dataset was loaded using the Pandas library.

2. **Column Renaming**

   * Complex column names were simplified to make analysis easier.

3. **Handling Missing Values**

   * Any missing or invalid values were checked and removed.

4. **Encoding Categorical Data**

   * The categorical variables such as **Crop** and **State** were converted into numerical values using **Label Encoding**.

5. **Feature Selection**

   * Input features were selected and separated from the target variable.

Input Features:

* Crop
* State
* Cost of Cultivation (A2+FL)
* Cost of Cultivation (C2)
* Cost of Production

Target Variable:

* Yield

---

### 5. Train-Test Split

The dataset was divided into training and testing sets to evaluate model performance.

* **Training Data:** 80%
* **Testing Data:** 20%

This ensures that the model learns from one portion of the data and is evaluated on unseen data.

---

### 6. Machine Learning Model

The **Random Forest Regressor** algorithm was used to train the model.

Random Forest is an ensemble learning method that builds multiple decision trees and combines their outputs to produce more accurate predictions.

**Reasons for choosing Random Forest:**

* Works well with tabular datasets
* Handles nonlinear relationships
* Reduces overfitting compared to single decision trees
* Provides feature importance analysis

---

### 7. Model Training

The model was trained using the training dataset. During training, the algorithm learned relationships between cultivation costs, crop types, and the resulting yield.

After training, the model was used to make predictions on the testing dataset.

---

### 8. Model Evaluation

To evaluate the model performance, the following metrics were used:

**Mean Absolute Error (MAE)**
Measures the average difference between predicted and actual values.

**R² Score (Coefficient of Determination)**
Measures how well the model explains the variance in the target variable.

**Results**

* Mean Absolute Error (MAE): **35.63**
* R² Score: **0.916**

An R² score of **0.91** indicates that the model explains approximately **91% of the variance in crop yield**, which demonstrates strong predictive capability.

---

### 9. Feature Importance

Random Forest provides insight into which features influence the predictions the most. Feature importance analysis showed that cultivation costs have the greatest impact on crop yield prediction.

Key influential features include:

* Cost of Cultivation (C2)
* Cost of Production
* Cost of Cultivation (A2+FL)

These factors play a major role in determining agricultural productivity.

---

### 10. Conclusion

In this project, a machine learning model was successfully developed to predict crop yield using agricultural cost data. The Random Forest Regressor achieved a high accuracy with an R² score of 0.916.

The model demonstrates that machine learning can effectively analyze agricultural data and assist in predicting crop productivity. Such predictive systems can support better agricultural planning and decision-making.

---

### 11. Learnings

Through this project, the following concepts were learned:

* Data preprocessing and cleaning using Pandas
* Encoding categorical variables for machine learning
* Splitting datasets into training and testing sets
* Training regression models using Scikit-learn
* Evaluating model performance using MAE and R² score
* Understanding feature importance in machine learning models

This project provided practical experience in building an end-to-end machine learning pipeline for real-world agricultural data.

---

### 12. Future Improvements

Possible improvements for the project include:

* Using larger agricultural datasets
* Including additional features such as rainfall, soil quality, and weather conditions
* Comparing multiple machine learning models such as Gradient Boosting and XGBoost
* Deploying the model as a web application for farmers and agricultural planners

---

**Technologies Used**

* Python
* Pandas
* Scikit-learn
* Matplotlib
* Jupyter Notebook

---
