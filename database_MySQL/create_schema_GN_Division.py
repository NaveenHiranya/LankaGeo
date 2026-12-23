import mysql.connector
import os

from pathlib import Path
from dotenv import load_dotenv


# --------------------------------
# Configuration
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


# --------------------------------
# Create database and table
# --------------------------------

def create_database():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "")
    )

    cursor = connection.cursor()

    try:

        # Create database
        cursor.execute("""
            CREATE DATABASE IF NOT EXISTS lankageo
            CHARACTER SET utf8mb4
            COLLATE utf8mb4_unicode_ci
        """)

        cursor.execute("USE lankageo")

        # Create locations table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS locations (
                id VARCHAR(20) PRIMARY KEY,

                level TINYINT UNSIGNED NOT NULL,

                name_en VARCHAR(255) NULL,
                name_local VARCHAR(255) NULL,

                parent_id VARCHAR(20),

                postal_codes JSON,

                latitude DECIMAL(10, 7),
                longitude DECIMAL(10, 7),

                CONSTRAINT fk_location_parent
                    FOREIGN KEY (parent_id)
                    REFERENCES locations(id)
                    ON UPDATE CASCADE
                    ON DELETE RESTRICT,

                CONSTRAINT chk_location_level
                    CHECK (level BETWEEN 1 AND 4),

                CONSTRAINT chk_location_coordinates
                    CHECK (
                        (latitude IS NULL AND longitude IS NULL)
                        OR
                        (
                            latitude BETWEEN -90 AND 90
                            AND longitude BETWEEN -180 AND 180
                        )
                    ),

                INDEX idx_parent_id (parent_id),
                INDEX idx_level (level),
                INDEX idx_name_en (name_en)
            ) ENGINE=InnoDB
        """)

        # Allow missing names in existing tables
        cursor.execute("""
            ALTER TABLE locations
            MODIFY COLUMN name_en VARCHAR(255) NULL,
            MODIFY COLUMN name_local VARCHAR(255) NULL
        """)

        # Update administrative level constraint
        cursor.execute("""
            SELECT COUNT(*)
            FROM information_schema.TABLE_CONSTRAINTS
            WHERE CONSTRAINT_SCHEMA = 'lankageo'
            AND TABLE_NAME = 'locations'
            AND CONSTRAINT_NAME = 'chk_location_level'
        """)

        constraint_exists = cursor.fetchone()[0]

        if constraint_exists:
            cursor.execute("""
                ALTER TABLE locations
                DROP CHECK chk_location_level
            """)

        cursor.execute("""
            ALTER TABLE locations
            ADD CONSTRAINT chk_location_level
            CHECK (level BETWEEN 1 AND 4)
        """)

        connection.commit()

        print("LankaGeo database created successfully!")
        print("Administrative levels 1-4 supported.")
        print("English and local names can now be NULL.")

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()


if __name__ == "__main__":
    create_database()