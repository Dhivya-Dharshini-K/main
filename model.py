import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import json
import os

def train_model():
    # Load or generate dataset
    if not os.path.exists('food_reorder_dataset.csv'):
        print("Generating dataset...")
        import generate_dataset

    df = pd.read_csv('food_reorder_dataset.csv')
    print(f"Loaded {len(df)} rows")

    # Features and target
    cat_cols = ['gender', 'location', 'order_time', 'day_of_week',
                'food_item', 'food_category', 'payment_method']
    num_cols = ['age', 'order_amount', 'delivery_time_minutes', 'discount_used',
                'feedback_rating', 'previous_orders_count', 'last_order_days_ago',
                'avg_order_value', 'is_weekend', 'festival_or_holiday',
                'delivery_delay', 'customer_satisfaction']

    # Encode categorical columns
    label_encoders = {}
    df_enc = df.copy()
    for col in cat_cols:
        le = LabelEncoder()
        df_enc[col] = le.fit_transform(df[col].astype(str))
        label_encoders[col] = le

    feature_cols = cat_cols + num_cols
    X = df_enc[feature_cols]
    y = df_enc['reordered']

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train model
    model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, output_dict=True)
    cm = confusion_matrix(y_test, y_pred).tolist()
    fi = dict(zip(feature_cols, model.feature_importances_.tolist()))

    print(f"Accuracy: {acc:.4f}")
    print(classification_report(y_test, y_pred))

    # Save model and encoders
    joblib.dump(model, 'random_forest_model.pkl')
    joblib.dump(label_encoders, 'label_encoders.pkl')

    # Save metrics
    metrics = {
        'accuracy': round(acc, 4),
        'precision': round(report['weighted avg']['precision'], 4),
        'recall': round(report['weighted avg']['recall'], 4),
        'f1_score': round(report['weighted avg']['f1-score'], 4),
        'confusion_matrix': cm,
        'feature_importance': fi,
        'feature_cols': feature_cols,
        'cat_cols': cat_cols
    }
    with open('model_metrics.json', 'w') as f:
        json.dump(metrics, f)

    print("Model and metrics saved!")
    return acc

if __name__ == '__main__':
    train_model()
