# LankaGeo MySQL implementation

LankaGeo provides structured location data for Sri Lanka. This repository stores the administrative hierarchy in MySQL and includes a Flask example that lets users choose a location from Province down to Grama Niladhari (GN) Division.

## Example location selector

The example application is in [`location-selector-MySQL/`](location-selector-MySQL/). It queries the `locations` table through an API and displays the available administrative levels.

## Choose an implementation level

The two implementations use the same `locations` table and level numbering:

| Level | Administrative unit | Data file | Schema setup | Import script |
| --- | --- | --- | --- | --- |
| 3 | Divisional Secretariat (DS) Division | [`data/Divisional_Secretariat.json`](data/Divisional_Secretariat.json) | [`database_MySQL/create_schema_Divisional_Secretariat.py`](database_MySQL/create_schema_Divisional_Secretariat.py) | [`scripts_MySQL/import_mysql_Divisional_Secretariat.py`](scripts_MySQL/import_mysql_Divisional_Secretariat.py) |
| 4 | Grama Niladhari (GN) Division | [`data/GN_Division.json`](data/GN_Division.json) | [`database_MySQL/create_schema_GN_Division.py`](database_MySQL/create_schema_GN_Division.py) | [`scripts_MySQL/import_mysql_GN_Divisional.py`](scripts_MySQL/import_mysql_GN_Divisional.py) |

Level 3 data contains Province, District, and DS Division records. Level 4 data contains GN Division records, each linked to its parent DS Division. To use the selector through GN Division, import the Level 3 data first, then the Level 4 data.

## Requirements

- Python 3
- MySQL 8.0 or later
- Python packages: `mysql-connector-python`, `python-dotenv`, and `Flask`

Install the Python packages:

```bash
python -m pip install mysql-connector-python python-dotenv Flask
```

## Configure and import data

1. Copy [`.env.example`](.env.example) to `.env` and set your MySQL connection values:

   ```dotenv
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=root
   DB_PASSWORD=your_password
   DB_NAME=lankageo
   ```

2. Run the schema script for the level you want. For Level 4, run the Level 3 schema script first, then the Level 4 schema script:

   ```bash
   python database_MySQL/create_schema_Divisional_Secretariat.py
   python database_MySQL/create_schema_GN_Division.py
   ```

3. Import the matching data. For Level 4, import Level 3 before Level 4 so the GN Division parent records exist:

   ```bash
   python scripts_MySQL/import_mysql_Divisional_Secretariat.py
   python scripts_MySQL/import_mysql_GN_Divisional.py
   ```

The schema scripts currently create and select a database named `lankageo`, and create a table named `locations`. If you use different names, update those SQL statements in the schema scripts and the database/table references used by the application before running the setup.

## Run the example app

After importing the data, start the selector from the repository root:

```bash
python location-selector-MySQL/app.py
```

Open the local address printed by Flask in your browser. The selector requests Province, District, DS Division, and (when Level 4 data is imported) GN Division records from the database.

## MySQL schema files

- [Level 3 SQL schema](database_MySQL/schema_Divisional_Secretariat.sql)
- [Level 4 SQL schema](database_MySQL/schema_GN_Divison.sql)
