# This file is for loading the (historical + streaming data) into one place known as staging_rides via appendflow method and converting the json to spark dataframe using struct type

from pyspark import pipelines as dp
from pyspark.sql.functions import *
from pyspark.sql.types import *

rides_schema = StructType([StructField('event_id', StringType(), True), StructField('event_type', StringType(), True), StructField('event_timestamp', StringType(), True), StructField('ride_id', StringType(), True), StructField('customer_id', StringType(), True), StructField('customer_name', StringType(), True), StructField('driver_id', StringType(), True), StructField('driver_name', StringType(), True), StructField('driver_rating', DoubleType(), True), StructField('vehicle_id', StringType(), True), StructField('vehicle_type_id', StringType(), True), StructField('vehicle_type', StringType(), True), StructField('vehicle_model', StringType(), True), StructField('pickup_location_id', StringType(), True), StructField('pickup_city_id', StringType(), True), StructField('pickup_city', StringType(), True), StructField('pickup_state', StringType(), True), StructField('drop_location_id', StringType(), True), StructField('drop_city_id', StringType(), True), StructField('drop_city', StringType(), True), StructField('drop_state', StringType(), True), StructField('ride_type_id', StringType(), True), StructField('ride_type', StringType(), True), StructField('payment_method_id', StringType(), True), StructField('payment_method', StringType(), True), StructField('booking_timestamp', TimestampType(), True), StructField('pickup_timestamp', StringType(), True), StructField('dropoff_timestamp', StringType(), True), StructField('distance_km', DoubleType(), True), StructField('duration_minutes', LongType(), True), StructField('fare', DoubleType(), True), StructField('ride_status', StringType(), True)])

# creating a empty staging table for bulk rides static
dp.create_streaming_table("stg_rides") # Required only if the target table doesn't exist.
@dp.append_flow(
  target = "stg_rides"
)
def bulk_rides():
    df = spark.readStream.option("skipChangeCommits", "true").table('bulk_ride')
    return df


# creating a empty staging table for stream data
@dp.append_flow(
  target = "stg_rides"
)
def read_stream():
    df = spark.readStream.table('rides_raw')
    df_parsed = df.withColumn('parsed_rides',from_json(col('rides'),rides_schema)).select("parsed_rides.*")
    return df_parsed
  


  