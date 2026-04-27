from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import pandas as pd
import numpy as np
import joblib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from utils.database import init_db, log_prediction, log_training, get_prediction_history, get_training_logs
from utils.analytics import (get_kpis, get_top_foods, get_least_foods, get_location_orders,
                              get_reorder_split, get_rating_by_category, get_orders_by_day,
                              get_delay_vs_reorder, get_branch_recommendation, get_delivery_partner_need)

app = Flask(__name__)
app.secret_key = 'food_reorder_secret_2024'
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ── helpers ──────────────────────────────────────────────────────────────────

def load_model():
    if os.path.exists('random_forest_model.pkl') and os.path.exists('label_encoders.pkl'):
        model = joblib.load('random_forest_model.pkl')
        encoders = joblib.load('label_encoders.pkl')
        with open('model_metrics.json') as f:
            metrics = json.load(f)
        return model, encoders, metrics
    return None, None, None

def ensure_model():
    if not os.path.exists('random_forest_model.pkl'):
        if not os.path.exists('food_reorder_dataset.csv'):
            import generate_dataset
        import model as m
        m.train_model()

# ── startup ───────────────────────────────────────────────────────────────────

@app.before_request
def startup():
    app.before_request_funcs[None].remove(startup)
    init_db()
    ensure_model()

# ── routes ────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['GET'])
def predict_page():
    return render_template('predict.html')


@app.route('/predict', methods=['POST'])
def predict():
    model, encoders, metrics = load_model()
    if model is None:
        flash('Model not found. Please train first.', 'error')
        return redirect(url_for('predict_page'))

    form = request.form
    cat_cols = metrics['cat_cols']
    feature_cols = metrics['feature_cols']

    raw = {
        'gender': form.get('gender', 'Male'),
        'location': form.get('location', 'Chennai'),
        'order_time': form.get('order_time', 'Evening'),
        'day_of_week': form.get('day_of_week', 'Friday'),
        'food_item': form.get('food_item', 'Biryani'),
        'food_category': form.get('food_category', 'Rice'),
        'payment_method': form.get('payment_method', 'UPI'),
        'age': float(form.get('age', 25)),
        'order_amount': float(form.get('avg_order_value', 300)),
        'delivery_time_minutes': float(form.get('delivery_time_minutes', 30)),
        'discount_used': int(form.get('discount_used', 0)),
        'feedback_rating': float(form.get('feedback_rating', 4.0)),
        'previous_orders_count': float(form.get('previous_orders_count', 5)),
        'last_order_days_ago': float(form.get('last_order_days_ago', 10)),
        'avg_order_value': float(form.get('avg_order_value', 300)),
        'is_weekend': int(form.get('is_weekend', 0)),
        'festival_or_holiday': int(form.get('festival_or_holiday', 0)),
        'delivery_delay': int(form.get('delivery_delay', 0)),
        'customer_satisfaction': float(form.get('customer_satisfaction', 4.0))
    }

    row = {}
    for col in cat_cols:
        val = raw[col]
        le = encoders[col]
        if val in le.classes_:
            row[col] = le.transform([val])[0]
        else:
            row[col] = 0
    for col in feature_cols:
        if col not in cat_cols:
            row[col] = raw[col]

    X = pd.DataFrame([row])[feature_cols]
    pred = model.predict(X)[0]
    prob = model.predict_proba(X)[0]
    confidence = round(float(max(prob)) * 100, 1)

    result_text = 'Yes' if pred == 1 else 'No'

    # Suggested action
    if pred == 1 and raw['feedback_rating'] >= 4:
        action = "Likely Loyal Customer — Reward with loyalty points!"
    elif pred == 1 and raw['discount_used']:
        action = "Send a personalized discount to retain!"
    elif pred == 0 and raw['delivery_delay']:
        action = "Needs better delivery service — Improve ETA!"
    else:
        action = "Improve overall experience to convert this customer."

    log_prediction(form.get('customer_id', 'GUEST'), raw, result_text, confidence)

    return render_template('result.html',
                           result=result_text, confidence=confidence,
                           prob_yes=round(float(prob[1]) * 100, 1),
                           prob_no=round(float(prob[0]) * 100, 1),
                           action=action, form=form)


@app.route('/dashboard')
def dashboard():
    kpis = get_kpis()
    return render_template('dashboard.html', kpis=kpis)


@app.route('/api/analytics')
def api_analytics():
    return jsonify({
        'top_foods': get_top_foods(),
        'least_foods': get_least_foods(),
        'location_orders': get_location_orders(),
        'reorder_split': get_reorder_split(),
        'rating_by_category': get_rating_by_category(),
        'orders_by_day': get_orders_by_day(),
        'delay_vs_reorder': get_delay_vs_reorder()
    })


@app.route('/branch')
def branch():
    data = get_branch_recommendation()
    return render_template('branch_recommendation.html', data=data)


@app.route('/delivery')
def delivery():
    data = get_delivery_partner_need()
    return render_template('delivery_partners.html', data=data)


@app.route('/admin')
def admin():
    _, _, metrics = load_model()
    history = get_prediction_history(20)
    logs = get_training_logs()
    return render_template('admin.html', metrics=metrics, history=history, logs=logs)


@app.route('/admin/retrain', methods=['POST'])
def retrain():
    try:
        import model as m
        acc = m.train_model()
        log_training(acc, 'Manual retrain from admin')
        flash(f'Model retrained! Accuracy: {acc:.4f}', 'success')
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
    return redirect(url_for('admin'))


@app.route('/admin/upload', methods=['POST'])
def upload_csv():
    file = request.files.get('csv_file')
    if file and file.filename.endswith('.csv'):
        path = os.path.join(UPLOAD_FOLDER, 'food_reorder_dataset.csv')
        file.save(path)
        import shutil
        shutil.copy(path, 'food_reorder_dataset.csv')
        flash('Dataset uploaded successfully!', 'success')
    else:
        flash('Please upload a valid CSV file.', 'error')
    return redirect(url_for('admin'))


if __name__ == '__main__':
    app.run(debug=True)
