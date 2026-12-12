import json
import random
import uuid
from datetime import datetime, timedelta
from pathlib import Path
from faker import Faker


# ============================================================
# CONFIGURATION
# ============================================================

SEED = 42

random.seed(SEED)
Faker.seed(SEED)

fake = Faker("en_IN")


# ============================================================
# MASTER DATA
# ============================================================

CITY_DATA = [
    ("CITY001", "Delhi", "Delhi"),
    ("CITY002", "Mumbai", "Maharashtra"),
    ("CITY003", "Bengaluru", "Karnataka"),
    ("CITY004", "Hyderabad", "Telangana"),
    ("CITY005", "Chennai", "Tamil Nadu"),
    ("CITY006", "Kolkata", "West Bengal"),
    ("CITY007", "Pune", "Maharashtra"),
    ("CITY008", "Ahmedabad", "Gujarat"),
    ("CITY009", "Jaipur", "Rajasthan"),
    ("CITY010", "Lucknow", "Uttar Pradesh"),
    ("CITY011", "Chandigarh", "Chandigarh"),
    ("CITY012", "Dehradun", "Uttarakhand"),
    ("CITY013", "Haridwar", "Uttarakhand"),
    ("CITY014", "Roorkee", "Uttarakhand"),
    ("CITY015", "Saharanpur", "Uttar Pradesh"),
    ("CITY016", "Meerut", "Uttar Pradesh"),
    ("CITY017", "Agra", "Uttar Pradesh"),
    ("CITY018", "Kanpur", "Uttar Pradesh"),
    ("CITY019", "Varanasi", "Uttar Pradesh"),
    ("CITY020", "Noida", "Uttar Pradesh")
]


VEHICLE_TYPES = [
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


RIDE_TYPES = [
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


PAYMENT_METHODS = [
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
# GENERATE ONE RIDE EVENT
# ============================================================

def generate_ride_event():

    # --------------------------------------------------------
    # CUSTOMER
    # --------------------------------------------------------

    customer_city = random.choice(CITY_DATA)

    customer = {
        "customer_id": f"C{random.randint(1, 10000):06d}",
        "customer_name": fake.name(),
        "city_id": customer_city[0],
        "city": customer_city[1]
    }


    # --------------------------------------------------------
    # DRIVER
    # --------------------------------------------------------

    driver_number = random.randint(1, 2000)

    driver_city = random.choice(CITY_DATA)

    driver = {
        "driver_id": f"D{driver_number:05d}",
        "driver_name": fake.name(),
        "city_id": driver_city[0],
        "city": driver_city[1],
        "rating": round(random.uniform(3.5, 5.0), 2)
    }


    # --------------------------------------------------------
    # VEHICLE
    # --------------------------------------------------------

    vehicle_type = random.choice(VEHICLE_TYPES)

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

    vehicle = {
        "vehicle_id": f"V{random.randint(1, 2000):05d}",
        "vehicle_type_id": vehicle_type["vehicle_type_id"],
        "vehicle_type": vehicle_type["vehicle_type"],
        "vehicle_model": random.choice(
            vehicle_models[vehicle_type["vehicle_type_id"]]
        ),
        "capacity": vehicle_type["capacity"]
    }


    # --------------------------------------------------------
    # PICKUP AND DROP LOCATION
    # --------------------------------------------------------

    pickup_city = random.choice(CITY_DATA)

    drop_city = random.choice(CITY_DATA)

    while drop_city[0] == pickup_city[0]:
        drop_city = random.choice(CITY_DATA)


    pickup_location = {
        "location_id": f"LOC{random.randint(1, 100):04d}",
        "city_id": pickup_city[0],
        "city": pickup_city[1],
        "state": pickup_city[2]
    }

    drop_location = {
        "location_id": f"LOC{random.randint(1, 100):04d}",
        "city_id": drop_city[0],
        "city": drop_city[1],
        "state": drop_city[2]
    }


    # --------------------------------------------------------
    # RIDE TYPE
    # --------------------------------------------------------

    ride_type = random.choice(RIDE_TYPES)


    # --------------------------------------------------------
    # PAYMENT METHOD
    # --------------------------------------------------------

    payment_method = random.choice(PAYMENT_METHODS)


    # --------------------------------------------------------
    # TIMESTAMPS
    # --------------------------------------------------------

    booking_timestamp = (
        datetime.now()
        - timedelta(
            days=random.randint(0, 30),
            minutes=random.randint(0, 1440)
        )
    )

    pickup_timestamp = (
        booking_timestamp
        + timedelta(minutes=random.randint(2, 15))
    )

    duration_minutes = random.randint(5, 120)

    dropoff_timestamp = (
        pickup_timestamp
        + timedelta(minutes=duration_minutes)
    )


    # --------------------------------------------------------
    # RIDE MEASURES
    # --------------------------------------------------------

    distance_km = round(
        random.uniform(2, 60),
        2
    )


    # --------------------------------------------------------
    # FARE CALCULATION
    # --------------------------------------------------------

    base_fare = ride_type["base_fare"]

    distance_fare = round(
        distance_km * ride_type["per_km_rate"],
        2
    )

    fare = round(
        base_fare + distance_fare,
        2
    )


    # --------------------------------------------------------
    # RIDE STATUS
    # --------------------------------------------------------

    ride_status = random.choices(
        ["COMPLETED", "CANCELLED"],
        weights=[90, 10],
        k=1
    )[0]


    # --------------------------------------------------------
    # FINAL RIDE EVENT
    # --------------------------------------------------------

    ride_event = {

        "event_id": str(uuid.uuid4()),

        "event_type": "ride_booked",

        "event_timestamp": datetime.now().isoformat(),

        "ride_id": str(uuid.uuid4()),


        # Customer
        "customer_id": customer["customer_id"],
        "customer_name": customer["customer_name"],


        # Driver
        "driver_id": driver["driver_id"],
        "driver_name": driver["driver_name"],
        "driver_rating": driver["rating"],


        # Vehicle
        "vehicle_id": vehicle["vehicle_id"],
        "vehicle_type_id": vehicle["vehicle_type_id"],
        "vehicle_type": vehicle["vehicle_type"],
        "vehicle_model": vehicle["vehicle_model"],


        # Pickup
        "pickup_location_id": pickup_location["location_id"],
        "pickup_city_id": pickup_location["city_id"],
        "pickup_city": pickup_location["city"],
        "pickup_state": pickup_location["state"],


        # Drop
        "drop_location_id": drop_location["location_id"],
        "drop_city_id": drop_location["city_id"],
        "drop_city": drop_location["city"],
        "drop_state": drop_location["state"],


        # Ride
        "ride_type_id": ride_type["ride_type_id"],
        "ride_type": ride_type["ride_type"],


        # Payment
        "payment_method_id": payment_method["payment_method_id"],
        "payment_method": payment_method["payment_method"],


        # Time
        "booking_timestamp": booking_timestamp.isoformat(),
        "pickup_timestamp": pickup_timestamp.isoformat(),
        "dropoff_timestamp": dropoff_timestamp.isoformat(),


        # Measures
        "distance_km": distance_km,
        "duration_minutes": duration_minutes,
        "fare": fare,


        # Status
        "ride_status": ride_status
    }


    return ride_event


# ============================================================
# TEST DATA GENERATOR
# ============================================================

if __name__ == "__main__":

    ride = generate_ride_event()

    print("\nGenerated Ride Event")
    print("=" * 60)

    print(
        json.dumps(
            ride,
            indent=4,
            ensure_ascii=False
        )
    )