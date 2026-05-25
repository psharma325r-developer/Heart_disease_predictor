# Heart Disease Prediction Project

This project predicts heart disease using Machine Learning classification algorithms. The dataset is cleaned, preprocessed, analyzed, and trained using multiple models including Logistic Regression, KNN, Decision Tree, and Random Forest.

The best-performing model (Decision Tree Classifier) is exported using Pickle and can be used in a Streamlit web application.

## Project Workflow

1. Load Dataset  
2. Data Cleaning  
3. Remove Duplicate Values  
4. Rename Columns  
5. Outlier Detection and Handling  
6. Exploratory Data Analysis  
7. Correlation Analysis  
8. Feature Preprocessing  
9. Model Training  
10. Model Evaluation  
11. Model Export  

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Pickle

## Models Used

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Decision Tree Classifier
- Random Forest Classifier

## Best Model

Decision Tree Classifier performed best and was selected for deployment.

## Model Export

```python
pickle.dump(pipe1_dtc, open('pipe1_dtc.pkl', 'wb'))

## Files
heart.csv
pipe1_dtc.pkl
heart_disease_prediction.py
Heart_disease_predictor(1).ipynb
requirements.txt

## Run the Streamlit App
streamlit run app.py

## Install Dependencies
pip install -r requirements.txt

## Requirements
pandas
numpy
matplotlib
seaborn
scikit-learn
streamlit
