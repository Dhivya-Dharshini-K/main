# 🍔 Smart Food Reorder Prediction & Demand Forecasting System

A complete full-stack Machine Learning web application built with **Flask**, **Random Forest**, **Chart.js**, and **SQLite** to help food delivery businesses make smarter decisions.

---

## 🎯 Project Overview

This system helps a food delivery or restaurant business:

- **Predict** whether a customer will reorder food (ML-powered)
- **Analyze** top & least ordered food items
- **Visualize** location-wise demand on an interactive dashboard
- **Recommend** the best location to open a new branch
- **Estimate** whether more delivery partners are needed in each location

---

## 🚀 Features

| Module | Description |
|---|---|
| 🏠 Home | Hero landing page with system overview |
| 🧠 Predict Reorder | Form-based ML prediction with confidence score & action suggestion |
| 📊 Dashboard | 7 interactive Chart.js charts + 6 KPI cards |
| 🏪 Branch Recommendation | Data-driven scoring of best city to expand |
| 🏍️ Delivery Partners | Per-location priority scoring for staffing needs |
| ⚙️ Admin Panel | Model metrics, feature importance, retrain, CSV upload, logs |

---

## 🧠 Machine Learning

- **Algorithm:** Random Forest Classifier (`scikit-learn`)
- **Dataset:** 1500+ synthetic rows with realistic food ordering patterns
- **Preprocessing:** Label encoding for categorical columns
- **Evaluation:** Accuracy, Precision, Recall, F1-Score, Confusion Matrix
- **Persistence:** Model saved with `joblib` (`random_forest_model.pkl`)

### Features Used for Prediction
`gender`, `location`, `order_time`, `day_of_week`, `food_item`, `food_category`, `payment_method`, `age`, `order_amount`, `delivery_time_minutes`, `discount_used`, `feedback_rating`, `previous_orders_count`, `last_order_days_ago`, `avg_order_value`, `is_weekend`, `festival_or_holiday`, `delivery_delay`, `customer_satisfaction`

---

## 🛠️ Technologies Used

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Machine Learning | scikit-learn (Random Forest), pandas, numpy, joblib |
| Frontend | HTML5, CSS3, JavaScript |
| Charts | Chart.js |
| Database | SQLite |
| Icons | Font Awesome 6 |

---

## 📁 Project Structure

```
food-reorder-prediction/
├── app.py                      ← Flask application & all routes
├── model.py                    ← ML training pipeline
├── generate_dataset.py         ← Synthetic dataset generator
├── requirements.txt
├── README.md
├── food_reorder_dataset.csv    ← Auto-generated dataset
├── random_forest_model.pkl     ← Trained model
├── label_encoders.pkl          ← Saved label encoders
├── model_metrics.json          ← Accuracy, F1, feature importance
├── food_prediction.db          ← SQLite database
├── static/
│   ├── css/style.css           ← Full premium UI styles
│   └── js/script.js            ← Frontend interactivity
├── templates/
│   ├── base.html               ← Navbar, footer, flash messages
│   ├── index.html              ← Landing page
│   ├── predict.html            ← Prediction form
│   ├── result.html             ← Prediction result page
│   ├── dashboard.html          ← Analytics dashboard
│   ├── branch_recommendation.html
│   ├── delivery_partners.html
│   └── admin.html              ← Admin panel
├── uploads/                    ← Uploaded CSV files
└── utils/
    ├── __init__.py
    ├── database.py             ← SQLite operations
    └── analytics.py            ← All data aggregation logic
```

---

## ⚙️ Installation & Setup

### 1. Clone / Download the project
```bash
cd food-reorder-prediction
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate the dataset
```bash
python generate_dataset.py
```

### 4. Train the ML model
```bash
python model.py
```

### 5. Run the Flask app
```bash
python app.py
```

### 6. Open in browser
```
http://127.0.0.1:5000
```

---

## 📊 Dashboard Charts

1. **Top 10 Most Ordered Foods** — Horizontal bar chart
2. **Reorder vs Non-Reorder** — Doughnut chart
3. **Location-wise Orders** — Pie chart
4. **Orders by Day of Week** — Line chart
5. **Average Rating by Category** — Bar chart
6. **Delivery Delay vs Reorder Rate** — Comparative bar chart
7. **Least Ordered Foods** — Horizontal bar chart

---

## 🗃️ Database Tables

| Table | Purpose |
|---|---|
| `prediction_history` | Logs every prediction with input, result, confidence, timestamp |
| `model_training_logs` | Records accuracy after each retrain |

---

## 🔮 Future Enhancements

- Add time-series forecasting (ARIMA / LSTM) for daily demand
- Customer segmentation with K-Means clustering
- Real-time order feed integration via WebSockets
- Email alert when delivery delay rate crosses threshold
- Multi-user authentication for admin panel
- Export reports to PDF / Excel
- REST API for mobile app integration
