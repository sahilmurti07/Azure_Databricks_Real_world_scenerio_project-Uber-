
![Architecture Diagram](./PIPELINE_UBER.jpg)
# Real-Time Rideshare Analytics Platform
### End-to-End Data Engineering on Azure + Databricks

An Uber-style rideshare analytics pipeline that combines **real-time streaming events** with **historical batch data**, built on Azure Event Hubs, Azure Blob Storage, Databricks Lakeflow (Spark Declarative Pipelines), Delta Lake, and Unity Catalog — following a **medallion architecture (Bronze → Silver → Gold)** that culminates in a dimensional star schema ready for BI consumption.

---

## Architecture

```
                        ┌────────────────────────────────────────────────┐
   STREAMING SOURCE     │              AZURE EVENT HUBS                 │
   ride booking events  │   (Kafka protocol - SASL_SSL)                  │
   (JSON messages)      └───────────────┬────────────────────────────────┘
                                        │  readStream
                                        ▼
   BATCH SOURCE                 rides_raw (streaming table)
   Azure Blob Storage    ┌────────────────┴─────────────────┐
   historical JSON  ────►│  stg_rides  (append_flow: bulk +  │  BRONZE / STAGING
   (8 reference tables)  │  live stream, JSON parsed with    │  - schema-on-read
                         │  a strict StructType schema)      │
                         └────────────────┬─────────────────┘
                                            │ streaming JOINs with watermark
        ┌───────────┬───────────┬───────────┴──┬────────────┬──────────┐
        ▼           ▼           ▼              ▼            ▼          ▼
    customers    drivers     vehicles     vehicle_types  locations  ride_types
    payment_methods   (bronze reference tables from batch load)
        └───────────┴───────────┴──────┬───────┴────────────┴──────────┘
                                        ▼
                              silver_obt  (One Big Table)      SILVER
                                        │  Auto CDC flows
        ┌──────┬──────┬──────┬──────┬───┴───┬──────┬──────┐
        ▼      ▼      ▼      ▼      ▼       ▼      ▼      ▼
    dim_   dim_   dim_   dim_    dim_    dim_   dim_   fact    GOLD
    customer driver vehicle pickup  drop  ride_  pay-  (ride
                        location location type  ment    events)
                                STAR SCHEMA (SCD Type 1 dims + fact)
```

## Project Highlights

* **Hybrid ingestion** — live ride events streamed from **Azure Event Hubs** (Kafka-compatible endpoint, SASL_SSL) merged with **historical bulk data** from Azure Blob Storage using **`@dp.append_flow`** into a single staging streaming table.
* **Strict schema enforcement** — semi-structured Kafka JSON payloads parsed with an explicit `StructType` (schema-on-read with typed parsing), not inferred schemas.
* **Streaming joins with watermarking** — `silver_obt` built as a streaming table joining the ride event stream against 7 reference dimensions, with a **3-minute watermark on `booking_timestamp`** to bound state and control event-time lateness.
* **One Big Table → Star Schema** — the silver OBT feeds **7 conformed dimensions + 1 fact table**, each materialized with `create_streaming_table` + `create_auto_cdc_flow` (idempotent, incremental **SCD Type 1** upserts keyed by business keys and sequenced by `event_timestamp`).
* **Medallion architecture on Unity Catalog** — bronze (raw), silver (cleansed/conformed OBT), gold (dimensional model) with proper catalog/schema separation and Delta Lake tables at every layer.
* **Serverless + Photon** — the pipeline runs on serverless compute with the Photon engine for cost-efficient, fast updates.

## Tech Stack

| Layer | Technology |
| --- | --- |
| Streaming ingestion | Azure Event Hubs (Kafka protocol), Spark Structured Streaming |
| Batch ingestion | Azure Blob Storage (JSON), pandas → Spark |
| Orchestration & transformation | Databricks Lakeflow Spark Declarative Pipelines (SDP) |
| Storage | Delta Lake (streaming tables), Unity Catalog |
| Modeling | Star schema (SCD Type 1 dimensions + fact), One Big Table |
| Compute | Databricks serverless compute, Photon engine |

## Repository Structure

```
transformations/
├── ingest_Adls_files.ipynb   # Batch load: 8 historical JSON files → bronze Delta tables
├── ingest.py                 # Streaming source: Event Hubs (Kafka) → rides_raw
├── silver.py                 # append_flow merge of bulk + live events → stg_rides
├── silver_obt.sql            # Streaming-table OBT: watermarked joins w/ reference data
├── model.py                  # Gold layer: star schema via Auto CDC flows (SCD 1)
└── silverobt.ipynb           # Exploration / development notebook
```

## Data Model (Gold Layer)

* **Dimensions** — `dim_customer`, `dim_driver`, `dim_vehicle`, `dim_pickup_location`, `dim_drop_location`, `dim_ride_type`, `dim_payment_method`
* **Fact** — `fact` at the ride-event grain (event_id, keys to all dims, booking/pickup/dropoff timestamps, distance, duration, fare, ride status)

## Key Databricks Patterns Demonstrated

1. `@dp.table` / `@dp.view` declarative dataset definitions
2. `@dp.append_flow` — multiple flows (batch + stream) writing into one target
3. `create_streaming_table` + `create_auto_cdc_flow` — incremental, exactly-once CDC-style materialization
4. `skipChangeCommits` — ignoring upstream table maintenance commits while streaming
5. Watermarks on streaming joins for state management
6. Schema-on-read JSON parsing with `from_json`

## Getting Started

1. Provision an Azure Event Hubs namespace + hub for ride events and an Azure Storage account holding the historical JSON files.
2. Create a Databricks Unity Catalog catalog (e.g. `de_project_catalog`) with `bronze` and `silver` schemas.
3. Attach the source files to a Lakeflow Spark Declarative Pipeline and set the Event Hubs connection string in the pipeline configuration (store it in a **Databricks secret scope** — never hardcode it).
4. Start the pipeline; tables materialize incrementally from bronze through gold.
