import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import joblib

def train_demand_forecast_model():
    # 1. Load data
    try:
        df = pd.read_csv('historical_bookings.csv')
    except FileNotFoundError:
        print("historical_bookings.csv not found. Please run generate_data.py first.")
        return

    # Filter only approved bookings
    df = df[df['status'] == 'Approved']
    
    # Ensure date is datetime
    df['date'] = pd.to_datetime(df['date'])
    
    # 2. Aggregate demand per day per asset
    daily_demand = df.groupby(['date', 'asset_name']).size().reset_index(name='demand')
    
    # 3. Feature Engineering
    # Add day of week, month, is_weekend
    daily_demand['day_of_week'] = daily_demand['date'].dt.dayofweek
    daily_demand['month'] = daily_demand['date'].dt.month
    daily_demand['is_weekend'] = daily_demand['day_of_week'].apply(lambda x: 1 if x >= 5 else 0)
    
    # Encode asset names
    daily_demand['asset_code'] = daily_demand['asset_name'].astype('category').cat.codes
    
    # Store mapping
    asset_mapping = dict(enumerate(daily_demand['asset_name'].astype('category').cat.categories))
    joblib.dump(asset_mapping, 'asset_mapping.pkl')
    
    # 4. Prepare X and y
    features = ['day_of_week', 'month', 'is_weekend', 'asset_code']
    X = daily_demand[features]
    y = daily_demand['demand']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 5. Train Model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # 6. Evaluate
    predictions = model.predict(X_test)
    mse = mean_squared_error(y_test, predictions)
    rmse = np.sqrt(mse)
    
    print(f"Model trained successfully. RMSE: {rmse:.2f}")
    
    # 7. Save Model
    joblib.dump(model, 'demand_forecast_model.pkl')
    print("Model saved to 'demand_forecast_model.pkl'.")

if __name__ == "__main__":
    train_demand_forecast_model()
