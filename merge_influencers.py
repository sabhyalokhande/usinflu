#!/usr/bin/env python3
"""
Merge influencer datasets and remove duplicates
"""

import csv
import pandas as pd
from pathlib import Path

def merge_and_deduplicate():
    # Read the existing data
    existing_data = pd.read_csv('us_influ_data.csv')
    new_data = pd.read_csv('new_influencers.csv')
    
    print(f"Existing data: {len(existing_data)} rows")
    print(f"New data: {len(new_data)} rows")
    
    # Combine the datasets
    combined_data = pd.concat([existing_data, new_data], ignore_index=True)
    print(f"Combined data: {len(combined_data)} rows")
    
    # Remove duplicates based on instagram_username
    # Keep the first occurrence of each username
    deduplicated_data = combined_data.drop_duplicates(subset=['instagram_username'], keep='first')
    print(f"After removing duplicates: {len(deduplicated_data)} rows")
    
    # Remove rows where instagram_username is empty or NaN
    deduplicated_data = deduplicated_data.dropna(subset=['instagram_username'])
    deduplicated_data = deduplicated_data[deduplicated_data['instagram_username'] != '']
    print(f"After removing empty usernames: {len(deduplicated_data)} rows")
    
    # Save the merged and deduplicated data
    deduplicated_data.to_csv('us_influ_data.csv', index=False)
    
    # Create updated text file with usernames
    usernames = deduplicated_data['instagram_username'].tolist()
    with open('instagram_usernames.txt', 'w') as f:
        for username in usernames:
            f.write(f"{username}\n")
    
    print(f"\nFinal dataset saved to 'us_influ_data.csv'")
    print(f"Final usernames saved to 'instagram_usernames.txt'")
    print(f"Total unique Instagram usernames: {len(usernames)}")
    
    # Show some statistics
    print(f"\nStatistics:")
    print(f"- Total records: {len(deduplicated_data)}")
    print(f"- Unique usernames: {len(usernames)}")
    print(f"- Duplicates removed: {len(combined_data) - len(deduplicated_data)}")

if __name__ == "__main__":
    merge_and_deduplicate()
