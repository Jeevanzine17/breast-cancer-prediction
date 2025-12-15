# Breast Cancer Prediction System 🩺

A Machine Learning–based web application that predicts whether a breast tumor is **Benign** or **Malignant** using medical feature data.  
The system integrates a trained ML model with a modern, responsive Flask web interface.

---

## 📌 Project Overview

Breast cancer is one of the most common cancers worldwide. Early detection significantly improves survival rates.  
This project aims to assist in **early risk assessment** by analyzing tumor characteristics using Machine Learning.

---

## 🚀 Features

- ✅ Machine Learning prediction using Logistic Regression
- ✅ Web application built with Flask
- ✅ User-friendly UI with animations and dark mode
- ✅ Color-coded medical result (Safe / Danger)
- ✅ Confusion Matrix & ROC Curve visualization
- ✅ Real-time prediction
- ✅ Exam & deployment ready

---

## 🧠 Machine Learning Details

- **Algorithm Used:** Logistic Regression  
- **Dataset:** Breast Cancer Wisconsin Dataset (scikit-learn)
- **Number of Features:** 30 numerical medical features
- **Accuracy:** ~96.5%

### Model Evaluation
- Confusion Matrix
- ROC Curve
- AUC Score

---

## 🛠️ Technologies Used

| Category | Technology |
|------|------|
| Programming Language | Python |
| ML Library | Scikit-learn |
| Web Framework | Flask |
| Frontend | HTML, CSS |
| Visualization | Matplotlib, Seaborn |
| Model Storage | Joblib |

---

## 📂 Project Structure

BreastCancerMajorProject/
│
├── model/
│ └── breast_cancer_model.pkl
│
├── static/
│ ├── style.css
│ └── metrics/
│ ├── confusion_matrix.png
│ └── roc_curve.png
│
├── templates/
│ ├── index.html
│ ├── result.html
│ └── metrics.html
│
├── Dataset/
│ └── Dataset_master.xlsx
│
├── Data PreProcessing/
│ └── *.ipynb
│
├── app.py
├── model.py
├── requirements.txt
└── README.md


---

## ⚙️ How to Run Locally

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/breast-cancer-prediction.git
cd breast-cancer-prediction

2. Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate   # Linux / Mac

3. Install Dependencies
pip install -r requirements.txt

4. Train the Model (Once)
python model.py

5. Run the Web Application
python app.py

6. Open Browser
http://127.0.0.1:5000

📊 Model Evaluation Page

After running the app, visit:

http://127.0.0.1:5000/metrics


This page displays:

Confusion Matrix

ROC Curve

🌐 Deployment

The application can be deployed on platforms such as:

Render

Railway

AWS / Azure (Advanced)

For deployment, ensure:

app.run(host="0.0.0.0", port=5000)

⚠️ Disclaimer

This system is intended for educational and research purposes only.
It is not a substitute for professional medical diagnosis.

👨‍🎓 Academic Use

This project is suitable for:

MCA / BCA Major Project

Machine Learning coursework

Portfolio & GitHub showcase

📬 Author

Jivan Zine
MCA Graduate
📍 Pune, India

⭐ Acknowledgements

Scikit-learn team for the dataset

Flask community

Open-source contributors

📄 License

This project is licensed for academic and educational use.


---

# 3️⃣ FINAL GITHUB PUSH COMMANDS

Run these in project root:

```bash
git init
git add .
git commit -m "Initial commit: Breast Cancer Prediction System"
git branch -M main
git remote add origin https://github.com/your-username/breast-cancer-prediction.git
git push -u origin main