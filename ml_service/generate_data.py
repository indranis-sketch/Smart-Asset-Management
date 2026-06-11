import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_asset_data(num_records=5000):
    assets = [
        "DSLR Camera", "Studio Lighting", "Audio Mixer", "Microphone", 
        "Speaker System", "Stage Props", "Traditional Costume", "LED Screen"
    ]
    
    # Generate dates over the past 2 years
    end_date = datetime.now()
    start_date = end_date - timedelta(days=730)
    
    data = []
    
    for _ in range(num_records):
        asset = random.choice(assets)
        
        # Introduce some seasonality/patterns (e.g., more demand on weekends or near cultural fest months like Oct/Nov)
        random_days = random.randint(0, 730)
        booking_date = start_date + timedelta(days=random_days)
        
        # Increase probability if it's weekend
        if booking_date.weekday() >= 5 and random.random() > 0.3:
            # Let's say weekends have higher demand, so we might duplicate this entry to simulate higher volume
            data.append({
                "date": booking_date.strftime("%Y-%m-%d"),
                "asset_name": asset,
                "status": "Approved"
            })
            
        data.append({
            "date": booking_date.strftime("%Y-%m-%d"),
            "asset_name": asset,
            "status": "Approved" if random.random() > 0.1 else "Rejected"
        })
        
    df = pd.DataFrame(data)
    # Sort by date
    df = df.sort_values(by="date")
    
    # Save to CSV
    df.to_csv("historical_bookings.csv", index=False)
    print(f"Generated {len(df)} synthetic booking records and saved to 'historical_bookings.csv'.")

if __name__ == "__main__":
    generate_asset_data()
