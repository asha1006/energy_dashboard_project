import pandas as pd
import random

data = []
device_names = ["AC", "Fan", "Light", "PC", "Printer", "TV", "Router", "Heater"]

device_id = 1
for tower_id in range(1, 21):
    for room_num in range(1, 16):
        room_name = f"Room {room_num}"
        for d in device_names:
            data.append({
                "device_id": device_id,
                "tower_id": tower_id,
                "room_name": room_name,
                "device_name": d,
                "device_status": random.choice(["on", "off"]),
                "occupancy_status": random.choice(["occupied", "unoccupied"]),
                "energy_consumed_kWh": round(random.uniform(2, 10), 2),
                "cost_per_kWh": 7,
                "idle_time_minutes": random.randint(30, 240),
                "total_runtime_minutes": random.randint(1000, 3000)
            })
            device_id += 1

df = pd.DataFrame(data)
df.to_csv("data/devices.csv", index=False)
