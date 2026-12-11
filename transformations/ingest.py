# The file is for the ingestion of the events from the event hub 


from pyspark import pipelines as dp
from pyspark.sql.functions import *
from pyspark.sql.types import *

# Event Hubs configuration
EH_NAMESPACE                    = "deprojectevents"
EH_NAME                         = "project_events"
EH_CONN_STR                   = "<set-your-event-hub-connection-string>"  # removed hardcoded secret; use a Databricks secret scope or env var
# Kafka Consumer configuration

KAFKA_OPTIONS = {
  "kafka.bootstrap.servers"  : f"{EH_NAMESPACE}.servicebus.windows.net:9093",
  "subscribe"                : EH_NAME,
  "kafka.sasl.mechanism"     : "PLAIN",
  "kafka.security.protocol"  : "SASL_SSL",
  "kafka.sasl.jaas.config"   : f"kafkashaded.org.apache.kafka.common.security.plain.PlainLoginModule required username=\"$ConnectionString\" password=\"{EH_CONN_STR}\";",
  "kafka.request.timeout.ms" : 10000,
  "kafka.session.timeout.ms" : 10000,
  "maxOffsetsPerTrigger"     : 10000,
  "failOnDataLoss"           : "true",
  "startingOffsets"          : "earliest"
}

@dp.table
def rides_raw(): # This is the data table which fetching the events from event hub
    df = spark.readStream.format("kafka").options(**KAFKA_OPTIONS).load()
    df = df.withColumn('rides',col('value').cast(StringType()))
    return df

#  Apache Kafka acts as a high-throughput, distributed event-streaming platform used to ingest, store, and process real-time data streams at scale.









