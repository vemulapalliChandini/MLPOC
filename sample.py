import pandas as pd
import random
import numpy as np

# Number of records to generate
num_records = 1000

# Sample values
vehicle_models = ["Tata Ultra", "Ashok Leyland", "Eicher Pro", "BharatBenz", "Mahindra Blazo"]
fuel_types = ["Diesel", "Petrol", "CNG"]
transmission_types = ["Manual", "Automatic"]
route_types = ["Urban", "Highway", "Mixed"]
traffic_conditions = ["Low", "Medium", "Heavy"]
maintenance_types = ["Minor", "Major"]
conditions = ["Good", "Medium", "Poor"]
levels = ["Low", "Medium", "High"]

data = []

for i in range(1, num_records + 1):

    vehicle_age = random.randint(1, 10)

    fuel_efficiency = random.randint(8, 20)

    fuel_efficiency_trend = random.randint(-15, 5)

    maintenance_cost = random.randint(8000, 60000)

    breakdown_count = random.randint(0, 5)

    downtime_hours = random.randint(1, 30)

    battery_health = random.randint(55, 100)

    engine_temperature = random.randint(80, 110)

    tire_pressure = random.randint(26, 36)

    avg_speed = random.randint(30, 70)

    idle_time = round(random.uniform(0.5, 4.0), 1)

    utilization = random.randint(60, 95)

    fuel_consumed = random.randint(18, 50)

    route_efficiency = random.randint(50, 95)

    # Logic-based labels
    if maintenance_cost > 40000 or breakdown_count >= 3:
        maintenance_burden = "High"
    elif maintenance_cost > 20000:
        maintenance_burden = "Medium"
    else:
        maintenance_burden = "Low"

    if downtime_hours > 18:
        downtime_risk = "High"
    elif downtime_hours > 8:
        downtime_risk = "Medium"
    else:
        downtime_risk = "Low"

    if fuel_consumed > 38:
        predicted_fuel = "High"
    elif fuel_consumed > 25:
        predicted_fuel = "Medium"
    else:
        predicted_fuel = "Low"

    fleet_stress = random.choice(levels)

    row = {
        "Vehicle_ID": f"V{100 + i}",
        "Vehicle_Model": random.choice(vehicle_models),
        "Vehicle_Age": vehicle_age,
        "Fuel_Type": random.choice(fuel_types),
        "Transmission_Type": random.choice(transmission_types),
        "Engine_Size": round(random.uniform(2.0, 5.0), 1),
        "Route_Type": random.choice(route_types),
        "Avg_Daily_Distance": random.randint(100, 500),
        "Trips_Per_Day": random.randint(3, 10),
        "Avg_Load_Weight": random.randint(1000, 3500),
        "Avg_Speed": avg_speed,
        "Idle_Time_Hours": idle_time,
        "Traffic_Condition": random.choice(traffic_conditions),
        "Vehicle_Utilization_Percentage": utilization,
        "Fuel_Consumed_Per_Day": fuel_consumed,
        "Fuel_Cost_Per_Trip": random.randint(2000, 6000),
        "Fuel_Efficiency": fuel_efficiency,
        "Fuel_Efficiency_Trend": fuel_efficiency_trend,
        "Maintenance_Type": random.choice(maintenance_types),
        "Maintenance_Cost": maintenance_cost,
        "Days_Since_Last_Service": random.randint(10, 150),
        "Breakdown_Count_Last_Year": breakdown_count,
        "Downtime_Hours": downtime_hours,
        "Tire_Condition": random.choice(conditions),
        "Brake_Condition": random.choice(conditions),
        "Battery_Health_Percentage": battery_health,
        "Engine_Temperature": engine_temperature,
        "Tire_Pressure": tire_pressure,
        "Brake_Wear_Level": random.choice(levels),
        "Fleet_Stress_Level": fleet_stress,
        "Maintenance_Burden_Level": maintenance_burden,
        "Predicted_Fuel_Consumption": predicted_fuel,
        "Route_Efficiency_Score": route_efficiency,
        "Predicted_Downtime_Risk": downtime_risk
    }

    data.append(row)

# Create DataFrame
df = pd.DataFrame(data)

# Save dataset
df.to_csv("fleet_management_dataset.csv", index=False)

print("Dataset generated successfully!")
print(df.head())