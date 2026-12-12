import json
import random
from pathlib import Path
from faker import Faker

# ============================================================
# CONFIGURATION
# ============================================================

SEED = 42

random.seed(SEED)
Faker.seed(SEED)

fake = Faker("en_IN")

# Output directory
OUTPUT_DIR = Path("data/static")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# 1. LOCATIONS
# ============================================================

cities = [
    ("CITY001", "Delhi", "Delhi", 28.6139, 77.2090),
    ("CITY002", "Mumbai", "Maharashtra", 19.0760, 72.8777),
    ("CITY003", "Bengaluru", "Karnataka", 12.9716, 77.5946),
    ("CITY004", "Hyderabad", "Telangana", 17.3850, 78.4867),
    ("CITY005", "Chennai", "Tamil Nadu", 13.0827, 80.2707),
    ("CITY006", "Kolkata", "West Bengal", 22.5726, 88.3639),
    ("CITY007", "Pune", "Maharashtra", 18.5204, 73.8567),
    ("CITY008", "Ahmedabad", "Gujarat", 23.0225, 72.5714),
    ("CITY009", "Jaipur", "Rajasthan", 26.9124, 75.7873),
    ("CITY010", "Lucknow", "Uttar Pradesh", 26.8467, 80.9462),
    ("CITY011", "Chandigarh", "Chandigarh", 30.7333, 76.7794),
    ("CITY012", "Dehradun", "Uttarakhand", 30.3165, 78.0322),
    ("CITY013", "Haridwar", "Uttarakhand", 29.9457, 78.1642),
    ("CITY014", "Roorkee", "Uttarakhand", 29.8543, 77.8880),
    ("CITY015", "Saharanpur", "Uttar Pradesh", 29.9680, 77.5552),
    ("CITY016", "Meerut", "Uttar Pradesh", 28.9845, 77.7064),
    ("CITY017", "Agra", "Uttar Pradesh", 27.1767, 78.0081),
    ("CITY018", "Kanpur", "Uttar Pradesh", 26.4499, 80.3319),
    ("CITY019", "Varanasi", "Uttar Pradesh", 25.3176, 82.9739),
    ("CITY020", "Noida", "Uttar Pradesh", 28.5355, 77.3910),
]

locations = []

for i in range(100):

    city_id, city, state, lat, lon = random.choice(cities)

    locations.append({
        "location_id": f"LOC{i + 1:04d}",
        "city_id": city_id,
        "city": city,
        "state": state,
        "latitude": round(lat + random.uniform(-0.05, 0.05), 6),
        "longitude": round(lon + random.uniform(-0.05, 0.05), 6)
    })


# ============================================================
# 2. VEHICLE TYPES
# ============================================================

vehicle_types = [
    {
        "vehicle_type_id": "VT01",
        "vehicle_type": "Auto",
        "capacity": 3
    },
    {
        "vehicle_type_id": "VT02",
        "vehicle_type": "Mini",
        "capacity": 4
    },
    {
        "vehicle_type_id": "VT03",
        "vehicle_type": "Sedan",
        "capacity": 4
    },
    {
        "vehicle_type_id": "VT04",
        "vehicle_type": "SUV",
        "capacity": 6
    },
    {
        "vehicle_type_id": "VT05",
        "vehicle_type": "Premium",
        "capacity": 4
    }
]


# ============================================================
# 3. RIDE TYPES
# ============================================================

ride_types = [
    {
        "ride_type_id": "RT01",
        "ride_type": "Auto",
        "base_fare": 40.0,
        "per_km_rate": 12.0
    },
    {
        "ride_type_id": "RT02",
        "ride_type": "Mini",
        "base_fare": 55.0,
        "per_km_rate": 14.0
    },
    {
        "ride_type_id": "RT03",
        "ride_type": "Sedan",
        "base_fare": 80.0,
        "per_km_rate": 18.0
    },
    {
        "ride_type_id": "RT04",
        "ride_type": "SUV",
        "base_fare": 110.0,
        "per_km_rate": 22.0
    },
    {
        "ride_type_id": "RT05",
        "ride_type": "Premium",
        "base_fare": 150.0,
        "per_km_rate": 30.0
    }
]


# ============================================================
# 4. PAYMENT METHODS
# ============================================================

payment_methods = [
    {
        "payment_method_id": "PM01",
        "payment_method": "UPI"
    },
    {
        "payment_method_id": "PM02",
        "payment_method": "Credit Card"
    },
    {
        "payment_method_id": "PM03",
        "payment_method": "Debit Card"
    },
    {
        "payment_method_id": "PM04",
        "payment_method": "Cash"
    },
    {
        "payment_method_id": "PM05",
        "payment_method": "Wallet"
    }
]


# ============================================================
# 5. CUSTOMERS
# ============================================================

customers = []

city_ids = [city[0] for city in cities]

segments = [
    "Regular",
    "Premium",
    "Business",
    "New"
]

for i in range(10_000):

    customers.append({

        "customer_id": f"C{i + 1:06d}",

        "customer_name": fake.name(),

        "email": fake.email(),

        "phone": fake.msisdn()[:10],

        "city_id": random.choice(city_ids),

        "signup_date": fake.date_between(
            start_date="-3y",
            end_date="today"
        ).isoformat(),

        "customer_segment": random.choices(
            segments,
            weights=[65, 15, 10, 10]
        )[0]
    })


# ============================================================
# 6. VEHICLES
# ============================================================

vehicle_models = {

    "VT01": [
        "TVS King",
        "Bajaj RE",
        "Piaggio Ape"
    ],

    "VT02": [
        "Maruti WagonR",
        "Maruti Celerio",
        "Hyundai Grand i10"
    ],

    "VT03": [
        "Maruti Dzire",
        "Honda Amaze",
        "Hyundai Aura"
    ],

    "VT04": [
        "Kia Carens",
        "Mahindra XUV700",
        "Hyundai Alcazar"
    ],

    "VT05": [
        "Toyota Camry",
        "Skoda Superb",
        "Toyota Innova Hycross"
    ]
}

vehicles = []

for i in range(2_000):

    vehicle_type = random.choice(vehicle_types)

    vehicle_type_id = vehicle_type["vehicle_type_id"]

    vehicles.append({

        "vehicle_id": f"V{i + 1:05d}",

        "vehicle_type_id": vehicle_type_id,

        "vehicle_model": random.choice(
            vehicle_models[vehicle_type_id]
        ),

        "vehicle_year": random.randint(
            2019,
            2025
        ),

        "capacity": vehicle_type["capacity"]
    })


# ============================================================
# 7. DRIVERS
# ============================================================

drivers = []

driver_statuses = [
    "Active",
    "Inactive",
    "Suspended"
]

for i in range(2_000):

    drivers.append({

        "driver_id": f"D{i + 1:05d}",

        "driver_name": fake.name(),

        "city_id": random.choice(city_ids),

        "vehicle_id": f"V{i + 1:05d}",

        "rating": round(
            random.uniform(3.5, 5.0),
            2
        ),

        "joining_date": fake.date_between(
            start_date="-4y",
            end_date="today"
        ).isoformat(),

        "driver_status": random.choices(
            driver_statuses,
            weights=[88, 9, 3]
        )[0]
    })


# ============================================================
# SAVE JSON FUNCTION
# ============================================================

def save_json(filename, data):

    file_path = OUTPUT_DIR / filename

    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=2,
            ensure_ascii=False
        )

    print(
        f"Created {filename}: {len(data):,} records"
    )


# ============================================================
# SAVE ALL DATASETS
# ============================================================

save_json(
    "locations.json",
    locations
)

save_json(
    "vehicle_types.json",
    vehicle_types
)

save_json(
    "ride_types.json",
    ride_types
)

save_json(
    "payment_methods.json",
    payment_methods
)

save_json(
    "customers.json",
    customers
)

save_json(
    "vehicles.json",
    vehicles
)

save_json(
    "drivers.json",
    drivers
)


print("\n===================================")
print("STATIC DATA GENERATION COMPLETED")
print("===================================")