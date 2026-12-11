# This is our gold layer file for make Dimensional modeling (dims & fact tables)

from pyspark import pipelines as dp
# =======================================================================================================
# 1. Dim Customer

@dp.view 
def dim_customer_view():
  df = spark.readStream.table("silver_obt")
  df = df.select("customer_id","customer_name","customer_email","customer_phone","customer_signup_date","customer_segment","event_timestamp")
  df = df.dropDuplicates(subset=["customer_id"])
  return df

dp.create_streaming_table("dim_customer")
dp.create_auto_cdc_flow(
  target = "dim_customer",
  source = "dim_customer_view",
  keys = ["customer_id"],
  sequence_by = "event_timestamp",
  stored_as_scd_type = 1, 
)
# =============================================================================================================
# 2. Dim Driver

@dp.view 
def dim_driver_view():
  df = spark.readStream.table("silver_obt")
  df = df.select("driver_id","driver_name","driver_rating","driver_joining_date","driver_status","event_timestamp")
  df = df.dropDuplicates(subset=["driver_id"])
  return df

dp.create_streaming_table("dim_driver")
dp.create_auto_cdc_flow(
  target = "dim_driver",
  source = "dim_driver_view",
  keys = ["driver_id"],
  sequence_by = "event_timestamp",
  stored_as_scd_type = 1, 
)

# =============================================================================================================
# 3. Dim Vehicle

@dp.view 
def dim_vehicle_view():
  df = spark.readStream.table("silver_obt")
  df = df.select("vehicle_id","vehicle_model","vehicle_year","vehicle_capacity","vehicle_type_id","vehicle_type","vehicle_type_capacity","event_timestamp")
  df = df.dropDuplicates(subset=["vehicle_id"])
  return df

dp.create_streaming_table("dim_vehicle")
dp.create_auto_cdc_flow(
  target = "dim_vehicle",
  source = "dim_vehicle_view",
  keys = ["vehicle_id"],
  sequence_by = "event_timestamp",
  stored_as_scd_type = 1, 
)

# =============================================================================================================
# 4. Dim location

@dp.view
def dim_pickup_location_view():
    df = spark.readStream.table("silver_obt")
    df = df.select(
        "pickup_location_id",
        "pickup_city_id",
        "pickup_city",
        "pickup_state",
        "pickup_latitude",
        "pickup_longitude",
        "event_timestamp",
    )
    df = df.dropDuplicates(subset=["pickup_location_id"])
    return df


dp.create_streaming_table("dim_pickup_location")

dp.create_auto_cdc_flow(
    target="dim_pickup_location",
    source="dim_pickup_location_view",
    keys=["pickup_location_id"],
    sequence_by="event_timestamp",
    stored_as_scd_type=1,
)
# ==========================================
# 5. Dim Drop Location
# ==========================================
@dp.view
def dim_drop_location_view():
    df = spark.readStream.table("silver_obt")
    df = df.select(
        "drop_location_id",
        "drop_city_id",
        "drop_city",
        "drop_state",
        "drop_latitude",
        "drop_longitude",
        "event_timestamp",
    )
    df = df.dropDuplicates(subset=["drop_location_id"])
    return df


dp.create_streaming_table("dim_drop_location")

dp.create_auto_cdc_flow(
    target="dim_drop_location",
    source="dim_drop_location_view",
    keys=["drop_location_id"],
    sequence_by="event_timestamp",
    stored_as_scd_type=1,
)

# ==========================================
# 6. Dim Ride Type
# ==========================================
@dp.view
def dim_ride_type_view():
    df = spark.readStream.table("silver_obt")
    df = df.select("ride_type_id", "ride_type", "base_fare", "per_km_rate", "event_timestamp")
    df = df.dropDuplicates(subset=["ride_type_id"])
    return df


dp.create_streaming_table("dim_ride_type")

dp.create_auto_cdc_flow(
    target="dim_ride_type",
    source="dim_ride_type_view",
    keys=["ride_type_id"],
    sequence_by="event_timestamp",
    stored_as_scd_type=1,
)

# ==========================================
# 7. Dim Payment Method
# ==========================================
@dp.view
def dim_payment_method_view():
    df = spark.readStream.table("silver_obt")
    df = df.select("payment_method_id", "payment_method", "event_timestamp")
    df = df.dropDuplicates(subset=["payment_method_id"])
    return df


dp.create_streaming_table("dim_payment_method")

dp.create_auto_cdc_flow(
    target="dim_payment_method",
    source="dim_payment_method_view",
    keys=["payment_method_id"],
    sequence_by="event_timestamp",
    stored_as_scd_type=1,
)

# =============================================================================================================
# 8. Fact Table

@dp.view
def fact_view():
    df = spark.readStream.table("silver_obt")
    df = df.select(
      "event_id",
       "customer_id",
        "driver_id",
        "vehicle_id",
        "vehicle_type_id",
        "pickup_location_id",
        "drop_location_id",
        "ride_type_id",
        "payment_method_id",
      "event_type",
      "event_timestamp",
        "ride_id",
        "booking_timestamp",
        "pickup_timestamp",
        "dropoff_timestamp",
        "distance_km",
        "duration_minutes",
        "fare",
        "ride_status" 
    )
    return df


dp.create_streaming_table("fact")

dp.create_auto_cdc_flow(
    target="fact",
    source="fact_view",
    keys=["event_id"],
    sequence_by="event_timestamp",
    stored_as_scd_type=1,
)
