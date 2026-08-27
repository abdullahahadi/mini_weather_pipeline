import requests
from temperatureDB import TemperatureDB

db = TemperatureDB()


url = "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&daily=temperature_2m_max&current=temperature_2m&timezone=Europe%2FBerlin&past_days=7"

# Fetch data with error handling
try:
    response = requests.get(url)
    response.raise_for_status()
    content = response.json()
except Exception as e:
    print(f"API Error: {e}")
    exit()



# Prepare data
tuples_list = [
    (
        content["latitude"],
        content["longitude"],
        content["timezone"],
        content["daily"]["time"][i],
        content["daily"]["temperature_2m_max"][i],
    )
    for i in range(len(content["daily"]["time"]))
]

# Insert records
db.insert_data(tuple_list=tuples_list)

def show_summary(records, label):
    if not records:
        print(f"No records for {label}")
        return
    
    temps = [r[5] for r in records]
    print(f"\n{label}:")
    print(f"📍 {records[0][3]}")
    print(f"🌡️  Highest: {max(temps)}°C")
    print(f"🌡️  Lowest:  {min(temps)}°C")


# Display results
show_summary(db.get_last_7_days(), "Last 7 Days")
show_summary(db.get_future_7_days(), "Future 7 Days")


