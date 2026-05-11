import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import joblib
import os

# Load dataset
_df = pd.read_csv("fleet_data.csv")

# Encode categorical columns
categorical_cols = [
    'Vehicle_Model',
    'Fuel_Type',
    'Transmission_Type',
    'Route_Type',
    'Traffic_Condition',
    'Maintenance_Type',
    'Tire_Condition',
    'Brake_Condition'
]

encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    _df[col] = le.fit_transform(_df[col])
    encoders[col] = le

# --------------------------
# Fuel Consumption Model
# --------------------------

fuel_features = [
    'Vehicle_Age',
    'Engine_Size',
    'Avg_Daily_Distance',
    'Trips_Per_Day',
    'Avg_Load_Weight',
    'Avg_Speed',
    'Idle_Time_Hours',
    'Vehicle_Utilization_Percentage'
]

X_fuel = _df[fuel_features]
y_fuel = _df['Fuel_Consumed_Per_Day']

fuel_model = RandomForestRegressor()
fuel_model.fit(X_fuel, y_fuel)

# --------------------------
# Maintenance Cost Model
# --------------------------

maintenance_features = [
    'Vehicle_Age',
    'Odometer_Reading',
    'Days_Since_Last_Service',
    'Breakdown_Count_Last_Year',
    'Downtime_Hours',
    'Engine_Temperature'
]

# Create sample odometer column if not present
if 'Odometer_Reading' not in _df.columns:
    _df['Odometer_Reading'] = [50000, 25000, 85000]

X_maint = _df[maintenance_features]
y_maint = _df['Maintenance_Cost']

maintenance_model = RandomForestRegressor()
maintenance_model.fit(X_maint, y_maint)

# Save models
os.makedirs('models', exist_ok=True)

joblib.dump(fuel_model, 'models/fuel_model.pkl')
joblib.dump(maintenance_model, 'models/maintenance_model.pkl')

print("Models trained and saved successfully")