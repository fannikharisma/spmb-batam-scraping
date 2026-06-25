import os
import requests
import csv

def scrape_data():
    base_url = "https://spmb-batam.id/api/v1/info/pendaftar"
    params = {
        "jenjang": "SD",
        "page": 1,
        "limit": 100,
        "search": "SD NEGERI 009 BATAM KOTA"
    }

    all_data = []

    print("Starting data extraction from SPMB Batam API...")
    
    while True:
        print(f"Fetching page {params['page']}...")
        try:
            response = requests.get(base_url, params=params, timeout=30)
            response.raise_for_status()
            res_json = response.json()
        except requests.RequestException as e:
            print(f"Error fetching page {params['page']}: {e}")
            break
        except ValueError:
            print(f"Error: Response from page {params['page']} is not valid JSON")
            break

        # Extract records
        records = res_json.get("data", [])
        if not records:
            print("No more records found. Stopping.")
            break
            
        all_data.extend(records)
        print(f"Retrieved {len(records)} records from page {params['page']}. Total records so far: {len(all_data)}")

        meta = res_json.get("meta", {})
        limit = meta.get("limit", params["limit"])
        total = meta.get("total", 0)

        # Stop if we have fetched all records or if the current page returned fewer records than the limit
        if len(all_data) >= total or len(records) < limit:
            break

        params["page"] += 1

    if all_data:
        csv_file = "pendaftar.csv"
        
        # Collect all unique keys from all records to handle varying fields across records
        headers = []
        seen = set()
        for record in all_data:
            for key in record.keys():
                if key not in seen:
                    seen.add(key)
                    headers.append(key)
        
        try:
            with open(csv_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=headers)
                writer.writeheader()
                writer.writerows(all_data)
            print(f"\nSuccess! Successfully extracted {len(all_data)} records and saved them to '{csv_file}'.")
        except IOError as e:
            print(f"Error saving data to CSV file: {e}")
    else:
        print("\nNo data was extracted.")

if __name__ == "__main__":
    scrape_data()
