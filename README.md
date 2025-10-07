# 🎓 Learning Path Recommendation System

A personalized recommendation system that suggests learning modules to interns based on their past learning behavior using **Collaborative Filtering (Matrix Factorization)**.

---

## 🚀 Features

* Recommends learning modules for each intern
* Uses **SVD (Singular Value Decomposition)** for collaborative filtering
* Backend built with **Flask**
* Frontend built with **HTML, CSS, JavaScript**
* Dataset with 50 sample entries

---

## 🗂️ Folder Structure

```
learning-path-recommender/
│
├── backend/
│   ├── app.py              # Flask API backend
│   ├── model.py            # SVD model and recommendation logic
│   └── data.csv            # Sample dataset (50 rows)
│
├── frontend/
│   ├── index.html          # UI for entering intern ID
│   ├── style.css           # Styling
│   └── script.js           # Fetch and display recommendations
│
├── requirements.txt        # Dependencies
└── README.md               # Project documentation
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/<your-username>/learning-path-recommender.git
cd learning-path-recommender
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Backend

```bash
python backend/app.py
```

### 4️⃣ Open the Frontend

Open `frontend/index.html` in your browser.

---

## 💡 Example Usage

1. Enter any intern ID between **1–12** in the input box.
2. Click **“Get Recommendations”**.
3. The system will display top courses and predicted ratings.

---

## 🧠 Tech Stack

* **Python (Flask)** — Backend API
* **JavaScript, HTML, CSS** — Frontend
* **Pandas, scikit-surprise** — Recommendation Engine
* **Git & GitHub** — Version Control

---

## 📊 Model Details

* **Algorithm:** SVD (Matrix Factorization)
* **Library:** `surprise`
* **Evaluation Metric:** RMSE (Root Mean Square Error)

---

## 🧑‍💻 Author

Developed by **Sehar Bashir**
GitHub: [@SeharBashir](https://github.com/SeharBashir)
