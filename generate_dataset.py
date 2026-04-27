import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)
N = 1500

locations = ['Coimbatore', 'Chennai', 'Bangalore', 'Hyderabad', 'Pune',
             'Mumbai', 'Delhi', 'Kochi', 'Mysore', 'Madurai']

food_items = [
    'Biryani', 'Butter Chicken', 'Paneer Tikka', 'Dosa', 'Idli',
    'Burger', 'Pizza', 'Pasta', 'Fried Rice', 'Noodles',
    'Chole Bhature', 'Dal Makhani', 'Samosa', 'Pav Bhaji', 'Vada Pav',
    'Shawarma', 'Sandwich', 'Wrap', 'Thali', 'Poha',
    'Upma', 'Paratha', 'Uttapam', 'Dhokla', 'Misal Pav'
]

food_categories = {
    'Biryani': 'Rice', 'Butter Chicken': 'Non-Veg', 'Paneer Tikka': 'Veg',
    'Dosa': 'South Indian', 'Idli': 'South Indian', 'Burger': 'Fast Food',
    'Pizza': 'Fast Food', 'Pasta': 'Italian', 'Fried Rice': 'Chinese',
    'Noodles': 'Chinese', 'Chole Bhature': 'North Indian', 'Dal Makhani': 'North Indian',
    'Samosa': 'Snacks', 'Pav Bhaji': 'Street Food', 'Vada Pav': 'Street Food',
    'Shawarma': 'Non-Veg', 'Sandwich': 'Fast Food', 'Wrap': 'Fast Food',
    'Thali': 'Veg', 'Poha': 'Snacks', 'Upma': 'South Indian',
    'Paratha': 'North Indian', 'Uttapam': 'South Indian', 'Dhokla': 'Snacks',
    'Misal Pav': 'Street Food'
}

payment_methods = ['UPI', 'Credit Card', 'Debit Card', 'Cash', 'Wallet']
days_of_week = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
order_times = ['Morning', 'Afternoon', 'Evening', 'Night']
genders = ['Male', 'Female']

data = []
for i in range(N):
    location = random.choice(locations)
    food_item = random.choice(food_items)
    food_category = food_categories[food_item]
    day = random.choice(days_of_week)
    is_weekend = 1 if day in ['Saturday', 'Sunday'] else 0
    festival = random.choices([0, 1], weights=[0.8, 0.2])[0]
    age = random.randint(18, 60)
    gender = random.choice(genders)
    prev_orders = random.randint(1, 50)
    last_order_days = random.randint(1, 90)
    avg_order_value = round(random.uniform(100, 800), 2)
    order_amount = round(avg_order_value * random.uniform(0.8, 1.2), 2)
    delivery_time = random.randint(15, 90)
    discount_used = random.choices([0, 1], weights=[0.4, 0.6])[0]
    payment = random.choice(payment_methods)
    feedback = round(random.uniform(1, 5), 1)
    delivery_delay = 1 if delivery_time > 50 else 0
    order_time = random.choice(order_times)
    customer_satisfaction = round(random.uniform(1, 5), 1)

    # Target: reorder logic based on realistic patterns
    score = 0
    if prev_orders > 10: score += 2
    if feedback >= 4: score += 2
    if discount_used: score += 1
    if delivery_delay == 0: score += 2
    if customer_satisfaction >= 4: score += 2
    if last_order_days < 15: score += 2
    if is_weekend or festival: score += 1

    prob = min(0.95, max(0.05, score / 12))
    reordered = 1 if random.random() < prob else 0

    data.append({
        'customer_id': f'CUST{1000+i}',
        'age': age,
        'gender': gender,
        'location': location,
        'order_time': order_time,
        'day_of_week': day,
        'food_item': food_item,
        'food_category': food_category,
        'order_amount': order_amount,
        'delivery_time_minutes': delivery_time,
        'discount_used': discount_used,
        'payment_method': payment,
        'feedback_rating': feedback,
        'previous_orders_count': prev_orders,
        'last_order_days_ago': last_order_days,
        'avg_order_value': avg_order_value,
        'is_weekend': is_weekend,
        'festival_or_holiday': festival,
        'delivery_delay': delivery_delay,
        'customer_satisfaction': customer_satisfaction,
        'reordered': reordered
    })

df = pd.DataFrame(data)
df.to_csv('food_reorder_dataset.csv', index=False)
print(f"Dataset generated: {len(df)} rows")
print(f"Reorder rate: {df['reordered'].mean():.2%}")
