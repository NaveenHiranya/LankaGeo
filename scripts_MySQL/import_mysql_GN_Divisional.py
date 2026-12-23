import json
import os
import mysql.connector

from pathlib import Path
from dotenv import load_dotenv


# --------------------------------
# Configuration
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

JSON_FILE = (
    BASE_DIR
    / "data"
    / "CleanedData"
    / "GN_Division.json"
)

BATCH_SIZE = 100


# --------------------------------
# MySQL connection
# --------------------------------

def get_connection():

    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "lankageo")
    )


# --------------------------------
# Load JSON data
# --------------------------------

def load_json():

    print("Reading JSON file...")

    with open(JSON_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, list):
        records = data

    elif isinstance(data, dict) and isinstance(data.get("data"), list):
        records = data["data"]

    else:
        raise ValueError("Unsupported JSON structure.")

    print(f"Found {len(records)} records.")

    return records


# --------------------------------
# Transform JSON into MySQL format
# --------------------------------

def transform_record(record):

    name = record.get("name") or {}
    parent = record.get("parent") or {}
    geo = record.get("geo") or {}

    return (
        record["id"],
        int(record["level"]),

        name.get("en") or None,
        name.get("local") or None,

        parent.get("id"),

        json.dumps(
            record.get("zip_codes") or [],
            ensure_ascii=False
        ),

        float(geo["lat"]) if geo.get("lat") not in (None, "") else None,
        float(geo["lon"]) if geo.get("lon") not in (None, "") else None
    )


# --------------------------------
# Validate basic required fields
# --------------------------------

def validate_records(records):

    seen_ids = set()
    unnamed_records = 0

    for record in records:

        if not record.get("id"):
            raise ValueError("A record is missing its ID.")

        if record["id"] in seen_ids:
            raise ValueError(f"Duplicate ID: {record['id']}")

        seen_ids.add(record["id"])

        if int(record["level"]) != 4:
            raise ValueError(
                f"Invalid level for record {record['id']}. "
                "Only level 4 (GN Division) is supported."
            )

        name = record.get("name") or {}

        if not name.get("en") and not name.get("local"):
            unnamed_records += 1

        parent = record.get("parent") or {}

        if not parent.get("id"):
            raise ValueError(
                f"Missing parent ID: {record['id']}"
            )

        if int(parent.get("level", 0)) != 3:
            raise ValueError(
                f"Invalid parent level for record {record['id']}. "
                "GN Division must belong to a DS Division."
            )

    print("Basic validation passed.")

    print(f"Total records: {len(records)}")
    print(f"Records without names: {unnamed_records}")


# --------------------------------
# Import into MySQL
# --------------------------------

def import_records(records):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO locations (
            id,
            level,
            name_en,
            name_local,
            parent_id,
            postal_codes,
            latitude,
            longitude
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)

        ON DUPLICATE KEY UPDATE
            level = VALUES(level),
            name_en = VALUES(name_en),
            name_local = VALUES(name_local),
            parent_id = VALUES(parent_id),
            postal_codes = VALUES(postal_codes),
            latitude = VALUES(latitude),
            longitude = VALUES(longitude)
    """

    total = len(records)

    try:

        for start in range(0, total, BATCH_SIZE):

            batch = records[start:start + BATCH_SIZE]

            values = [
                transform_record(record)
                for record in batch
            ]

            cursor.executemany(query, values)

            connection.commit()

            processed = min(start + len(batch), total)

            print(f"Processed {processed}/{total} records")

        print("\nGN Division import completed successfully!")

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()


# --------------------------------
# Main
# --------------------------------

def main():

    if not JSON_FILE.exists():
        raise FileNotFoundError(
            f"JSON file not found: {JSON_FILE}"
        )

    records = load_json()

    if not records:
        print("No records found.")
        return

    validate_records(records)

    import_records(records)


if __name__ == "__main__":
    main()