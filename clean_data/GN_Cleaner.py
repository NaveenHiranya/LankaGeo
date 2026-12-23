import json
import csv
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input and output files
INPUT_FILE = BASE_DIR / "data" / "CleanedData" / "GN_Division.json"
OUTPUT_FILE = BASE_DIR / "data" / "CleanedData" / "GN_Division.csv"


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, dict):
        data = data.get("data", [])

    return data


def export_to_csv(records):
    headers = [
        "id",
        "level",
        "name_en",
        "name_local",
        "parent_id",
        "postal_codes",
        "latitude",
        "longitude"
    ]

    with open(OUTPUT_FILE, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)

        # Write column names
        writer.writerow(headers)

        for record in records:
            parent = record.get("parent") or {}
            geo = record.get("geo") or {}

            postal_codes = json.dumps(
                record.get("zip_codes") or [],
                ensure_ascii=False
            )

            writer.writerow([
                record.get("id"),
                record.get("level"),
                record.get("name", {}).get("en"),
                record.get("name", {}).get("local"),
                parent.get("id"),
                postal_codes,
                f"{float(geo['lat']):.7f}" if geo.get("lat") else "",
                f"{float(geo['lon']):.7f}" if geo.get("lon") else ""
            ])

    print(f"Successfully exported {len(records)} records.")
    print(f"CSV file: {OUTPUT_FILE}")


if __name__ == "__main__":
    records = load_json(INPUT_FILE)
    export_to_csv(records)