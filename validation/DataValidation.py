import json
from pathlib import Path
from collections import Counter


# ============================================
# CONFIGURATION
# ============================================

BASE_DIR = Path(__file__).resolve().parent.parent

GN_FILE = (
    BASE_DIR / "data" / "CleanedData" / "GN_Division.json"
)

DS_FILE = (
    BASE_DIR / "data" / "CleanedData" / "Divisional_Secretariat.json"
)

REPORT_FILE = (
    BASE_DIR / "data" / "CleanedData" / "GN_validation_report.txt"
)


# ============================================
# LOAD JSON
# ============================================

def load_json(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, list):
        return data

    elif isinstance(data, dict) and isinstance(data.get("data"), list):
        return data["data"]

    raise ValueError(f"Unsupported JSON structure: {file_path}")


# ============================================
# VALIDATION
# ============================================

def validate_dataset(gn_records, ds_records):

    errors = []
    warnings = []

    seen_ids = set()

    # Build DS Division ID lookup
    ds_lookup = {
        record["id"]: record
        for record in ds_records
        if record.get("id")
    }

    print("\nStarting GN Division validation...\n")

    for index, record in enumerate(gn_records):

        record_id = record.get("id")

        # --------------------------------
        # 1. ID validation
        # --------------------------------

        if not record_id:

            errors.append(
                f"Record {index}: Missing ID"
            )

            continue

        if record_id in seen_ids:

            errors.append(
                f"{record_id}: Duplicate ID"
            )

        seen_ids.add(record_id)

        # --------------------------------
        # 2. Administrative level
        # --------------------------------

        try:

            if int(record.get("level", 0)) != 4:

                errors.append(
                    f"{record_id}: Invalid level"
                )

        except (ValueError, TypeError):

            errors.append(
                f"{record_id}: Invalid level value"
            )

        # --------------------------------
        # 3. Name validation
        # --------------------------------

        name = record.get("name") or {}

        if not isinstance(name, dict):

            errors.append(
                f"{record_id}: Invalid name structure"
            )

            name = {}

        if not name.get("en") and not name.get("local"):

            warnings.append(
                f"{record_id}: Both English and local names are missing"
            )

        elif not name.get("en"):

            warnings.append(
                f"{record_id}: English name is missing"
            )

        elif not name.get("local"):

            warnings.append(
                f"{record_id}: Local name is missing"
            )

        # --------------------------------
        # 4. Parent validation
        # --------------------------------

        parent = record.get("parent") or {}

        if not isinstance(parent, dict):

            errors.append(
                f"{record_id}: Invalid parent structure"
            )

            continue

        parent_id = parent.get("id")

        if not parent_id:

            errors.append(
                f"{record_id}: Missing parent ID"
            )

        else:

            if int(parent.get("level", 0) or 0) != 3:

                errors.append(
                    f"{record_id}: Parent level is not 3"
                )

            if parent_id not in ds_lookup:

                errors.append(
                    f"{record_id}: Parent DS Division "
                    f"{parent_id} does not exist in DS dataset"
                )

        # --------------------------------
        # 5. Geographic validation
        # --------------------------------

        geo = record.get("geo") or {}

        if not isinstance(geo, dict):

            errors.append(
                f"{record_id}: Invalid geo structure"
            )

            geo = {}

        lat = geo.get("lat")
        lon = geo.get("lon")

        if lat not in (None, "") and lon not in (None, ""):

            try:

                lat = float(lat)
                lon = float(lon)

                if not -90 <= lat <= 90:

                    errors.append(
                        f"{record_id}: Invalid latitude {lat}"
                    )

                if not -180 <= lon <= 180:

                    errors.append(
                        f"{record_id}: Invalid longitude {lon}"
                    )

            except (ValueError, TypeError):

                errors.append(
                    f"{record_id}: Invalid geographic coordinates"
                )

        elif lat not in (None, "") or lon not in (None, ""):

            warnings.append(
                f"{record_id}: Only one coordinate is available"
            )

        else:

            warnings.append(
                f"{record_id}: Geographic coordinates are missing"
            )

        # --------------------------------
        # 6. Postal code validation
        # --------------------------------

        postal_codes = record.get("zip_codes")

        if postal_codes is None:

            warnings.append(
                f"{record_id}: Postal codes are missing"
            )

        elif not isinstance(postal_codes, list):

            errors.append(
                f"{record_id}: Invalid postal_codes structure"
            )

        else:

            for postal_code in postal_codes:

                if not isinstance(postal_code, str):

                    errors.append(
                        f"{record_id}: Invalid postal code format"
                    )

        # --------------------------------
        # Progress
        # --------------------------------

        if (index + 1) % 1000 == 0:

            print(
                f"Validated {index + 1}/{len(gn_records)} records"
            )

    # ============================================
    # RESULTS
    # ============================================

    print("\n============================================")
    print("GN DIVISION VALIDATION RESULTS")
    print("============================================")

    print(f"Total GN records : {len(gn_records)}")
    print(f"Unique IDs       : {len(seen_ids)}")
    print(f"DS records       : {len(ds_lookup)}")
    print(f"Errors           : {len(errors)}")
    print(f"Warnings         : {len(warnings)}")

    print("============================================")

    # ============================================
    # ERROR REPORT
    # ============================================

    if errors:

        print("\nERRORS:")

        for error in errors[:30]:
            print("ERROR:", error)

        if len(errors) > 30:
            print(f"... and {len(errors) - 30} more errors")

    # ============================================
    # WARNING REPORT
    # ============================================

    if warnings:

        print("\nWARNINGS:")

        for warning in warnings[:20]:
            print("WARNING:", warning)

        if len(warnings) > 20:
            print(f"... and {len(warnings) - 20} more warnings")

    # ============================================
    # SAVE REPORT
    # ============================================

    with open(REPORT_FILE, "w", encoding="utf-8") as file:

        file.write("LANKAGEO - GN DIVISION VALIDATION REPORT\n")
        file.write("=" * 50 + "\n\n")

        file.write(f"Total records: {len(gn_records)}\n")
        file.write(f"Unique IDs: {len(seen_ids)}\n")
        file.write(f"DS records: {len(ds_lookup)}\n")
        file.write(f"Errors: {len(errors)}\n")
        file.write(f"Warnings: {len(warnings)}\n\n")

        file.write("\nERRORS\n")
        file.write("=" * 50 + "\n")

        for error in errors:
            file.write(error + "\n")

        file.write("\nWARNINGS\n")
        file.write("=" * 50 + "\n")

        for warning in warnings:
            file.write(warning + "\n")

    print(f"\nFull report saved to:\n{REPORT_FILE}")

    if errors:

        print("\nDATASET VALIDATION FAILED.")

    else:

        print("\nDATASET VALIDATION PASSED.")


# ============================================
# MAIN
# ============================================

def main():

    if not GN_FILE.exists():
        raise FileNotFoundError(f"GN file not found: {GN_FILE}")

    if not DS_FILE.exists():
        raise FileNotFoundError(f"DS file not found: {DS_FILE}")

    print("Loading GN Division dataset...")
    gn_records = load_json(GN_FILE)

    print("Loading DS Division dataset...")
    ds_records = load_json(DS_FILE)

    validate_dataset(gn_records, ds_records)


if __name__ == "__main__":
    main()