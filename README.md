# LankaGeo

LankaGeo is an open source project that organizes Sri Lanka's administrative location data into a consistent, reusable format. It covers the administrative hierarchy from provinces and districts through Divisional Secretariat (DS) Divisions to Grama Niladhari (GN) Divisions, with English and local-language names, identifiers, and parent relationships.

The project is intended as a practical data resource for developers building applications that need reliable location selection or location-aware records in Sri Lanka. Use it for address forms, registration flows, dashboards, reporting, search, and other applications that need a shared set of administrative locations.

## Data for applications

The main, cleaned JSON datasets are in [`data/CleanedData/`](https://github.com/NaveenHiranya/LankaGeo/tree/main/data/CleanedData). They are ready to consume from applications and include records with stable IDs, administrative levels, English and local names, parent IDs, and other available fields.

- [Divisional_Secretariat.json](https://github.com/NaveenHiranya/LankaGeo/blob/main/data/CleanedData/Divisional_Secretariat.json) contains Province, District, and DS Division records (Levels 1–3).
- [GN_Division.json](https://github.com/NaveenHiranya/LankaGeo/blob/main/data/CleanedData/GN_Division.json) contains GN Division records (Level 4), including their parent DS Division IDs.
- [`data/hierarchy.json`](https://github.com/NaveenHiranya/LankaGeo/blob/main/data/hierarchy.json) provides the nested Province → District → DS Division → GN Division structure, useful when an application needs the full hierarchy in one JSON document.

The data follows a clear parent-child hierarchy. An application can show the user one level at a time, then use each record's ID and parent ID to load the next level. This keeps selection interfaces and database relationships straightforward. For smaller or purpose-built use cases, the `data/` directory also includes separate province, district, DS Division, GN Division, and flat JSON files.

## MySQL implementation

For a ready-made MySQL implementation, use the [`LankaGeo-MySQL-v1.0.0` folder](https://github.com/NaveenHiranya/LankaGeo/tree/main/LankaGeo-MySQL-v1.0.0). Clone the repository and enter that folder:

```bash
git clone https://github.com/NaveenHiranya/LankaGeo.git
cd LankaGeo/LankaGeo-MySQL-v1.0.0
```

Or [download the MySQL v1.0.0 ZIP file](https://github.com/NaveenHiranya/LankaGeo/raw/refs/heads/main/ZIP_Files/LankaGeo-MySQL-v1.0.0.zip) from `ZIP_Files`.

The package includes MySQL schema setup scripts, JSON-to-MySQL import scripts, and a small Flask location selector. Follow its [setup guide](https://github.com/NaveenHiranya/LankaGeo/blob/main/LankaGeo-MySQL-v1.0.0/README.md) to configure the database and load the data. Import the parent DS Division records before the GN Division records so the parent-child relationship is available.

### Choose a data level

**Level 3 — Province, District, and DS Division**

![Level 3 location hierarchy](images/LEVEL3.png)

Use this level when the application needs locations through the DS Division level. The MySQL package uses `data/Divisional_Secretariat.json` and the matching Level 3 schema and import scripts.

**Level 4 — Province, District, DS Division, and GN Division**

![Level 4 location hierarchy](images/LEVEL4.png)

Use this level when the application needs GN Division selection too. Load the Level 3 parent records first, then import `data/GN_Division.json` with the Level 4 schema and import script. The images above are also included in the MySQL package's `images/` folder.

## Technologies

- **JSON** for portable administrative location datasets.
- **MySQL** for relational storage of locations, levels, and parent IDs.
- **Python** for schema creation and data import scripts.
- **Flask** for the example location-selector API and web application.
- **HTML, CSS, and JavaScript** for the selector interface.

## Releases

See [LankaGeo Releases](https://github.com/NaveenHiranya/LankaGeo/releases) for published versions and downloadable assets. The MySQL implementation is currently provided as `LankaGeo-MySQL-v1.0.0` in the repository and as a ZIP in `ZIP_Files`.

## Future improvements

- Expand Sinhala and Tamil language support.
- Regularly verify and update the data against official sources.
- Improve the accuracy of location names, administrative boundaries, and geographic information.
- Add examples for more data formats, APIs, and database systems.
- Keep documentation clear and up to date as the project changes and new releases are published.

## License and contributions

The LankaGeo project is licensed under the [MIT License](https://github.com/NaveenHiranya/LankaGeo/blob/main/LICENSE). The source dataset attribution included in the JSON files identifies Open Admin Data and its CC BY 4.0 terms; please retain that attribution when reusing the data.

Contributions are welcome. You can help by reporting data issues, improving documentation, suggesting features, or submitting code and data corrections through GitHub.

