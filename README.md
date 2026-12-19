Heart Disease Prediction API

Project Overview

This project is a Machine Learning-based Heart Disease Prediction API developed using FastAPI. It uses a Random Forest Classifier trained on the Heart Disease Dataset to predict whether a person may have heart disease based on 13 input features.

The application is Dockerized and deployed on Render, making the prediction API accessible online.

Project Objectives

- Build a Machine Learning model for heart disease prediction.
- Develop a REST API using FastAPI.
- Save the trained model using Joblib.
- Containerize the application using Docker.
- Deploy the application on Render.
- Test the API using Swagger UI.

Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- FastAPI
- Pydantic
- Joblib
- Docker
- Docker Compose
- Uvicorn
- Render
- GitHub

Dataset

Dataset Name: Heart Disease Dataset

Source: Kaggle

"Download Heart Disease Dataset" (https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset)

The dataset contains 1025 records and 14 columns, including 13 input features and 1 target column.

Machine Learning Model

Algorithm: Random Forest Classifier

Parameters:

- n_estimators = 100
- random_state = 42
- Train-Test Split = 80:20
- Stratified splitting was used.

Model Accuracy: 100% (1.0) on the test split.

Note: This is the result from the particular train-test split and does not guarantee the same performance on unseen real-world data.

The trained model was saved using Joblib as:

"heart_model.joblib"

Input Features

The API accepts the following 13 features:

1. age
2. sex
3. cp
4. trestbps
5. chol
6. fbs
7. restecg
8. thalach
9. exang
10. oldpeak
11. slope
12. ca
13. thal

Project Structure

heart-disease-prediction/
│
├── app/
│   ├── main.py
│   └── schemas.py
│
├── model/
│   └── heart_model.joblib
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

API Endpoints

Method| Endpoint| Description
GET| /health| Check API health
GET| /info| Get model information
POST| /predict| Predict heart disease

Prediction Example

Request JSON:

{
  "age": 52,
  "sex": 1,
  "cp": 0,
  "trestbps": 125,
  "chol": 212,
  "fbs": 0,
  "restecg": 1,
  "thalach": 168,
  "exang": 0,
  "oldpeak": 1.0,
  "slope": 2,
  "ca": 0,
  "thal": 2
}

The API returns a prediction and a result message.

Run the Project Locally

1. Clone the Repository

git clone https://github.com/Jahid-dev32/heart-disease-prediction.git
cd heart-disease-prediction

2. Install Dependencies

pip install -r requirements.txt

3. Run with Docker Compose

docker compose build
docker compose up

4. Open Swagger Documentation

http://localhost:8000/docs

Docker Deployment

The application uses a Dockerfile to create a containerized environment. Docker Compose is used to build and run the application.

Live Deployment

Render Live URL:

https://heart-disease-prediction-236u.onrender.com

Swagger API Documentation:

https://heart-disease-prediction-236u.onrender.com/docs

Health Check:

https://heart-disease-prediction-236u.onrender.com/health

GitHub Repository

https://github.com/Jahid-dev32/heart-disease-prediction

Conclusion

This project demonstrates how Machine Learning can be integrated with FastAPI to develop a prediction service. Docker provides a consistent deployment environment, while Render makes the API accessible online. The project covers the basic workflow of model training, API development, containerization, and cloud deployment.

Disclaimer: This project is for educational purposes only. It is not a medical diagnostic tool.
