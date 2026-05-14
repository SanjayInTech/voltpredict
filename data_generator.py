import pandas as pd
import numpy as np
import os

# Set random seed for reproducibility
np.random.seed(42)

def calculate_indian_bill(units, temp, appliances):
    # Indian Pricing Slabs (Typical)
    # Tier 1: 0-100 units @ ₹3.50
    # Tier 2: 101-300 units @ ₹5.50
    # Tier 3: 301-500 units @ ₹8.00
    # Tier 4: >500 units @ ₹10.00
    
    bill = 0
    if units <= 100:
        bill = units * 3.50
    elif units <= 300:
        bill = (100 * 3.50) + (units - 100) * 5.50
    elif units <= 500:
        bill = (100 * 3.50) + (200 * 5.50) + (units - 300) * 8.00
    else:
        bill = (100 * 3.50) + (200 * 5.50) + (200 * 8.00) + (units - 500) * 10.00
        
    # Temperature impact (AC/Cooling cost in India is significant)
    temp_penalty = max(0, temp - 27) * 45  # Rough estimate for cooling cost
    
    # Appliance load (Fixed charges/Load factor)
    load_charges = appliances * 15
    
    return bill + temp_penalty + load_charges

def generate_data(num_samples=1000):
    # Features
    usage_kwh = np.random.uniform(20, 1000, num_samples)  # Monthly units in India
    avg_temp = np.random.uniform(20, 48, num_samples)     # Typical Indian temperatures
    num_appliances = np.random.randint(1, 12, num_samples) 

    bill_amounts = []
    for u, t, a in zip(usage_kwh, avg_temp, num_appliances):
        base_bill = calculate_indian_bill(u, t, a)
        noise = np.random.normal(0, 50) # Noise in Rupees
        bill_amounts.append(max(100, base_bill + noise)) # Minimum bill ₹100

    df = pd.DataFrame({
        'Usage_kWh': usage_kwh,
        'Temperature': avg_temp,
        'Num_Appliances': num_appliances,
        'Bill_Amount_INR': bill_amounts
    })

    output_path = 'electricity_data_india.csv'
    df.to_csv(output_path, index=False)
    print(f"Generated {num_samples} samples with Indian Pricing and saved to {output_path}")

if __name__ == "__main__":
    generate_data()
