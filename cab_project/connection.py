import json
import os

from dotenv import load_dotenv
from azure.eventhub import EventHubProducerClient, EventData

from data import generate_ride_event


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv()

CONNECTION_STRING = os.getenv("EVENT_HUB_CONNECTION_STRING")
EVENT_HUB_NAME = os.getenv("EVENT_HUB_NAME")


# ============================================================
# VALIDATE CONFIGURATION
# ============================================================

if not CONNECTION_STRING:
    raise ValueError("EVENT_HUB_CONNECTION_STRING not found in .env")

if not EVENT_HUB_NAME:
    raise ValueError("EVENT_HUB_NAME not found in .env")


def send_ride_event():
    """Generate a ride event and send it to Azure Event Hub."""
    ride_event = generate_ride_event()
    ride_json = json.dumps(ride_event, ensure_ascii=False)

    producer = EventHubProducerClient.from_connection_string(
        conn_str=CONNECTION_STRING,
        eventhub_name=EVENT_HUB_NAME,
    )

    try:
        batch = producer.create_batch()
        batch.add(EventData(ride_json))
        producer.send_batch(batch)

        print("\n" + "=" * 60)
        print("RIDE EVENT SENT SUCCESSFULLY")
        print("=" * 60)
        print(json.dumps(ride_event, indent=4, ensure_ascii=False))

        return ride_event

    except Exception as e:
        print("\nFailed to send ride event.")
        print(f"Error: {e}")
        raise

    finally:
        producer.close()
        print("\nEvent Hub connection closed.")


if __name__ == "__main__":
    send_ride_event()