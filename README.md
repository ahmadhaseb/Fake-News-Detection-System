# 📰 Fake News Detection System

A Machine Learning-based Fake News Detection System developed using **Python, Scikit-learn, FastAPI, Streamlit, and Railway**. The application analyzes news articles and predicts whether they are **Real** or **Fake** using Natural Language Processing (NLP) and Machine Learning techniques.

---

## 📖 Project Overview

Fake news has become a major challenge in today's digital world. This project aims to automatically classify news articles as **Real** or **Fake** using Machine Learning.

The application consists of:

- **FastAPI** backend for handling prediction requests.
- **Railway** for backend deployment.
- **Streamlit** frontend for an interactive and user-friendly interface.
- **Passive Aggressive Classifier** trained on the ISOT Fake News Dataset.
- **TF-IDF Vectorizer** for text feature extraction.

---

## ✨ Features

- 📰 Fake News Detection
- 🤖 Machine Learning Prediction
- 🔤 TF-IDF Text Vectorization
- ⚡ FastAPI REST API
- ☁️ Railway Backend Deployment
- 💻 Streamlit Frontend
- 📊 User Input Summary
- 🎯 Real-Time Prediction
- 📱 Clean & Responsive Interface

---

## 🛠 Technologies Used

- Python
- Scikit-learn
- FastAPI
- Streamlit
- Railway
- Pandas
- NumPy
- Joblib
- Requests
- Uvicorn

---

## 🤖 Machine Learning Model

### Algorithm

- Passive Aggressive Classifier

### Feature Extraction

- TF-IDF Vectorizer

### Input

- News Article Text

### Output

- Real News
- Fake News

---

## 📂 Dataset

The model is trained using the **ISOT Fake News Dataset**.

### Dataset Files

- Fake.csv
- True.csv

### Labels

- **0 → Fake News**
- **1 → Real News**

---

## 📁 Project Structure

```text
Fake-News-Detection-System/
│
├── api.py
├── app.py
├── fake_news_predictor.pkl
├── vectorizer.pkl
├── requirements.txt
├── README.md
├── Fake.csv
├── True.csv
└── .gitignore
```

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/ahmadhaseb/Fake-News-Detection-System.git
```

### Open Project Folder

```bash
cd Fake-News-Detection-System
```

### Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## ▶ Run FastAPI Backend

```bash
python -m uvicorn api:app --reload
```

### API Documentation

Open your browser and visit:

```
 https://fake-news-detection-system-production-bbe5.up.railway.app/predict
```

---

## ▶ Run Streamlit Frontend

```bash
python -m streamlit run app.py
```

---

## ☁️ Deployment

### Backend

- FastAPI
- Railway

### Frontend

- Streamlit Community Cloud

The backend API is deployed on **Railway**, while the frontend is deployed on **Streamlit Community Cloud**. The Streamlit application communicates with the FastAPI backend through REST API requests.

---

## 📊 Application Workflow

1. User enters a news article in the Streamlit application.
2. Streamlit sends the request to the FastAPI backend hosted on Railway.
3. The TF-IDF Vectorizer converts the news text into numerical features.
4. The Passive Aggressive Classifier predicts whether the news is **Real** or **Fake**.
5. The prediction result is sent back to the Streamlit application.
6. The application displays the prediction along with the user input summary.

---

## 📈 Future Improvements

- Confidence Score
- Urdu News Detection
- Multi-language Support
- News Source Verification
- Explainable AI
- Prediction History
- User Authentication
- Database Integration

---

## 👨‍💻 Developer

**Haseeb Ahmad**

- BS Software Engineering
- Machine Learning & AI Enthusiast

---

## 📄 License

This project is developed for educational and learning purposes.

---

## ⭐ If you found this project helpful, please consider giving it a Star on GitHub!
