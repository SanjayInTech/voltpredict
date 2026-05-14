import joblib
import numpy as np
import os
import sys
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def load_resources():
    if os.path.exists('model.pkl') and os.path.exists('scaler.pkl'):
        model = joblib.load('model.pkl')
        scaler = joblib.load('scaler.pkl')
        return model, scaler
    else:
        print("\n[ERROR] Model or scaler not found! Please run 'model_trainer.py' first.")
        sys.exit(1)

def print_banner():
    print("\n" + "="*50)
    print("      VOLTPREDICT AI - ELECTRICITY FORECAST")
    print("      Standard: INDIA (INR)")
    print("="*50 + "\n")

def main():
    clear_screen()
    print_banner()
    
    print("Loading AI Engine...", end="\r")
    model, scaler = load_resources()
    time.sleep(0.5)
    print("✓ AI Engine Ready!     \n")

    while True:
        try:
            print("-" * 44)
            print("Enter Input Values (type 'exit' to quit)")
            print("-" * 44)
            
            usage_input = input("Units Used (kWh): ").strip().lower()
            if usage_input == 'exit': break
            usage = float(usage_input)
            
            temp_input = input("Avg Temp (deg C): ").strip().lower()
            if temp_input == 'exit': break
            temp = float(temp_input)
            
            appliances_input = input("Appliances:      ").strip().lower()
            if appliances_input == 'exit': break
            appliances = int(appliances_input)
            
            # Prediction
            features = np.array([[usage, temp, appliances]])
            features_scaled = scaler.transform(features)
            prediction = model.predict(features_scaled)[0]
            
            # Result Card
            print("\n" + "╔" + "═"*40 + "╗")
            print("║       FORECASTED MONTHLY BILL          ║")
            print("╠" + "═"*40 + "╣")
            print(f"║          INR {prediction:,.2f}               ║")
            print("╚" + "═"*40 + "╝")
            
            # Insights
            print("\nAI Insights:")
            if temp > 32:
                print(" [!] High temperature detected. AC usage is driving the cost.")
            if usage > 300:
                print(" [i] Usage is in the higher tier (Slab 3+).")
            if appliances > 8:
                print(" [i] High appliance count increases fixed load charges.")
            
            print("\n" + "-"*44 + "\n")
            
        except ValueError:
            print("\n[ERROR] Please enter numeric values.\n")
        except KeyboardInterrupt:
            print("\n\nExiting... Goodbye!")
            break

if __name__ == "__main__":
    main()
