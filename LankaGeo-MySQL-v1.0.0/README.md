# LankaGeo MySQL implementation

LankaGeo provides structured location data for Sri Lanka. This project stores Sri Lankan administrative locations in MySQL and includes a Flask example for selecting locations from Province to Grama Niladhari (GN) Division.

## Get the project

Clone the LankaGeo repository, then change into the MySQL implementation folder. Run the setup commands in this README from that folder:

```bash
git clone https://github.com/NaveenHiranya/LankaGeo.git
cd LankaGeo/LankaGeo-MySQL-v1.0.0
```
## Example location selector## Example location selector

The example is available in [`location-selector-MySQL/`](location-selector-MySQL/). It reads location records from the MySQL `locations` table and presents the administrative hierarchy in a web interface.

## Choose your implementation level

### Level 3 — Divisional Secretariat level

![Level 3 example](images/LEVEL3.png)

| Requirement | File |
| --- | --- |
| Location data | [`data/Divisional_Secretariat.json`](data/Divisional_Secretariat.json) |
| Create database schema | [`database_MySQL/create_schema_Divisional_Secretariat.py`](database_MySQL/create_schema_Divisional_Secretariat.py) |
| Import location data | [`scripts_MySQL/import_mysql_Divisional_Secretariat.py`](scripts_MySQL/import_mysql_Divisional_Secretariat.py) |
| MySQL schema SQL | [`database_MySQL/schema_Divisional_Secretariat.sql`](database_MySQL/schema_Divisional_Secretariat.sql) |
| Environment template | [`.env.example`](.env.example) |

This level includes Province, District, and Divisional Secretariat records.

### Level 4 — Grama Niladhari Division level

![Level 4 example](images/LEVEL4.png)

| Requirement | File |
| --- | --- |
| GN Division data | [`data/GN_Division.json`](data/GN_Division.json) |
| Parent DS data | [`data/Divisional_Secretariat.json`](data/Divisional_Secretariat.json) |
| Create Level 3 schema | [`database_MySQL/create_schema_Divisional_Secretariat.py`](database_MySQL/create_schema_Divisional_Secretariat.py) |
| Create Level 4 schema | [`database_MySQL/create_schema_GN_Division.py`](database_MySQL/create_schema_GN_Division.py) |
| Import parent DS data | [`scripts_MySQL/import_mysql_Divisional_Secretariat.py`](scripts_MySQL/import_mysql_Divisional_Secretariat.py) |
| Import GN Division data | [`scripts_MySQL/import_mysql_GN_Divisional.py`](scripts_MySQL/import_mysql_GN_Divisional.py) |
| MySQL schema SQL | [`database_MySQL/schema_GN_Divison.sql`](database_MySQL/schema_GN_Divison.sql) |
| Environment template | [`.env.example`](.env.example) |

Level 4 GN Division records refer to their parent DS Division. Import the Level 3 data before the Level 4 data.

## Requirements

- Python 3
- MySQL 8.0 or later
- Python packages: `mysql-connector-python`, `python-dotenv`, and `Flask`

Install the required packages:

```bash
python -m pip install mysql-connector-python python-dotenv Flask
```

## Configure MySQL

Create a `.env` file in the project root using [`.env.example`](.env.example) as the template, then set your connection details:

```dotenv
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=lankageo
```

The schema scripts create the `lankageo` database and `locations` table. If you use different database or table names, update the corresponding SQL and references in the scripts and example app.

## Set up and import

From the project root, run the schema and import scripts for your chosen level. For Level 4, run all four commands in this order so the GN Division parent records are present:

```bash
python database_MySQL/create_schema_Divisional_Secretariat.py
python scripts_MySQL/import_mysql_Divisional_Secretariat.py
python database_MySQL/create_schema_GN_Division.py
python scripts_MySQL/import_mysql_GN_Divisional.py
```

For Level 3 only, run the first two commands.

## Run the example

After importing the data, launch the Flask app from the project root:

```bash
python location-selector-MySQL/app.py
```

Open the local address shown by Flask. The selector supports Province, District, DS Division, and GN Division when Level 4 data is loaded.

