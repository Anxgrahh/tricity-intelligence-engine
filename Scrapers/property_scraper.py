import json
import time
import random
import os
from datetime import datetime

def scrape_tricity_properties():
    
    print("Starting Tricity Property Extraction Pipeline...")
    
    # Simulated scraping targets
    sectors = ["Aerocity, Mohali", "Sector 15, Chandigarh", "Zirakpur VIP Road", "Sector 82, Mohali"]
    types = ["2BHK Rent", "3BHK Sale", "Commercial Plot", "PG Room"]
    
    extracted_data = []
    
    for _ in range(5): # Simulating pulling 5 recent listings
        listing = {
            "listing_id": f"TRICITY-{random.randint(1000, 9999)}",
            "location": random.choice(sectors),
            "property_type": random.choice(types),
            "price_inr": random.randint(15000, 12500000), # Rent to high-end buy
            "extracted_at": datetime.now().isoformat()
        }
        extracted_data.append(listing)
        time.sleep(0.5) # Simulating the time it takes a website to load
        
    # Save the raw data to our local data folder
    date_str = datetime.now().strftime('%Y%m%d_%H%M')
    
    os.makedirs('data', exist_ok=True) 
    
    file_path = f"data/raw_properties_{date_str}.json"
    
    with open(file_path, "w") as f:
        json.dump(extracted_data, f, indent=4)
        
    print(f"✅ Extraction complete! Saved {len(extracted_data)} listings to {file_path}")

if __name__ == "__main__":
    scrape_tricity_properties()