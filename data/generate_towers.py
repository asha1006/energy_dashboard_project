import csv
import os

# Ensure 'data' directory exists
os.makedirs('data', exist_ok=True)

# Tower names from Tower A to Tower T (20 towers)
tower_names = [f"Tower {chr(65 + i)}" for i in range(20)]

# Write to towers.csv
with open("data/towers.csv", "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["tower_id", "tower_name"])
    for i, name in enumerate(tower_names, start=1):
        writer.writerow([i, name])

print("✅ towers.csv file created successfully with 20 towers.")
