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
TOTAL_RIDES = 2000

random.seed(SEED)
Faker.seed(SEED)

fake = Faker("en_IN")


# ============================================================
# MASTER DATA
# ============================================================

CITIES = [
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
        "base_fare": 40.0,
        "per_km_rate": 12.0
    },
    {
        "vehicle_type_id": "VT02",
        "vehicle_type": "Mini",
        "base_fare": 55.0,
        "per_km_rate": 14.0
    },
    {
        "vehicle_type_id": "VT03",
        "vehicle_type": "Sedan",
        "base_fare": 80.0,
        "per_km_rate": 18.0
    },
    {
        "vehicle_type_id": "VT04",
        "vehicle_type": "SUV",
        "base_fare": 110.0,
        "per_km_rate": 22.0
    },
    {
        "vehicle_type_id": "VT05",
        "vehicle_type": "Premium",
        "base_fare": 150.0,
        "per_km_rate": 30.0
    }
]


PAYMENT_METHODS = [
    ("PM01", "UPI"),
    ("PM02", "Credit Card"),
    ("PM03", "Debit Card"),
    ("PM04", "Cash"),
    ("PM05", "Wallet")
]


VEHICLE_MODELS = {
    "VT01": ["TVS King", "Bajaj RE", "Piaggio Ape"],
    "VT02": ["Maruti WagonR", "Maruti Celerio", "Hyundai Grand i10"],
    "VT03": ["Maruti Dzire", "Honda Amaze", "Hyundai Aura"],
    "VT04": ["Kia Carens", "Mahindra XUV700", "Hyundai Alcazar"],
    "VT05": ["Toyota Camry", "Skoda Superb", "Toyota Innova Hycross"]
}


# ============================================================
# GENERATE ONE HISTORICAL RIDE
# ============================================================

def generate_bulk_ride(ride_number):

    # --------------------------------------------------------
    # CUSTOMER
    # --------------------------------------------------------

    customer_city = random.choice(CITIES)

    customer_id = f"C{random.randint(1, 10000):06d}"
    customer_name = fake.name()


    # --------------------------------------------------------
    # DRIVER
    # --------------------------------------------------------

    driver_id = f"D{random.randint(1, 2000):05d}"
    driver_name = fake.name()
    driver_rating = round(random.uniform(3.5, 5.0), 2)


    # --------------------------------------------------------
    # VEHICLE
    # --------------------------------------------------------

    vehicle_type = random.choice(VEHICLE_TYPES)

    vehicle_id = f"V{random.randint(1, 2000):05d}"

    vehicle_model = random.choice(
        VEHICLE_MODELS[vehicle_type["vehicle_type_id"]]
    )


    # --------------------------------------------------------
    # PICKUP LOCATION
    # --------------------------------------------------------

    pickup_city = random.choice(CITIES)

    pickup_location_id = f"LOC{random.randint(1, 100):04d}"


    # --------------------------------------------------------
    # DROP LOCATION
    # --------------------------------------------------------

    drop_city = random.choice(CITIES)

    while drop_city[0] == pickup_city[0]:
        drop_city = random.choice(CITIES)

    drop_location_id = f"LOC{random.randint(1, 100):04d}"


    # --------------------------------------------------------
    # RIDE TYPE
    # --------------------------------------------------------

    # Keep ride type aligned with vehicle type
    ride_type_id = vehicle_type["vehicle_type_id"].replace("VT", "RT")
    ride_type = vehicle_type["vehicle_type"]

    base_fare = vehicle_type["base_fare"]
    per_km_rate = vehicle_type["per_km_rate"]


    # --------------------------------------------------------
    # PAYMENT
    # --------------------------------------------------------

    payment_method_id, payment_method = random.choice(
        PAYMENT_METHODS
    )


    # --------------------------------------------------------
    # TIMESTAMPS
    # --------------------------------------------------------

    # Generate historical data for January-June 2026
    start_date = datetime(2026, 1, 1)

    booking_timestamp = (
        start_date
        + timedelta(
            minutes=random.randint(
                0,
                181 * 24 * 60
            )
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

    distance_fare = round(
        distance_km * per_km_rate,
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
    # FINAL RIDE RECORD
    # --------------------------------------------------------

    ride = {

        "event_id": str(uuid.uuid4()),

        "event_type": "ride_booked",

        "event_timestamp": booking_timestamp.isoformat(),

        "ride_id": str(uuid.uuid4()),


        # Customer
        "customer_id": customer_id,
        "customer_name": customer_name,


        # Driver
        "driver_id": driver_id,
        "driver_name": driver_name,
        "driver_rating": driver_rating,


        # Vehicle
        "vehicle_id": vehicle_id,
        "vehicle_type_id": vehicle_type["vehicle_type_id"],
        "vehicle_type": vehicle_type["vehicle_type"],
        "vehicle_model": vehicle_model,


        # Pickup
        "pickup_location_id": pickup_location_id,
        "pickup_city_id": pickup_city[0],
        "pickup_city": pickup_city[1],
        "pickup_state": pickup_city[2],


        # Drop
        "drop_location_id": drop_location_id,
        "drop_city_id": drop_city[0],
        "drop_city": drop_city[1],
        "drop_state": drop_city[2],


        # Ride
        "ride_type_id": ride_type_id,
        "ride_type": ride_type,


        # Payment
        "payment_method_id": payment_method_id,
        "payment_method": payment_method,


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

    return ride


# ============================================================
# GENERATE BULK DATA
# ============================================================

if __name__ == "__main__":

    rides = []

    for i in range(1, TOTAL_RIDES + 1):

        ride = generate_bulk_ride(i)

        rides.append(ride)


    # --------------------------------------------------------
    # SAVE FILE
    # --------------------------------------------------------

    output_path = Path(__file__).parent.parent / "data" / "bulk_ride.json"

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            rides,
            file,
            indent=2,
            ensure_ascii=False
        )


    # --------------------------------------------------------
    # SUMMARY
    # --------------------------------------------------------

    print("=" * 60)
    print("BULK RIDE DATA GENERATED SUCCESSFULLY")
    print("=" * 60)

    print(f"Total rides : {len(rides)}")
    print(f"Output file : {output_path}")