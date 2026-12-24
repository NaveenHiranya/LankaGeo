-- ============================================
-- LankaGeo
-- Sri Lankan Administrative Locations Database
-- MySQL 8.0+
-- ============================================

CREATE DATABASE IF NOT EXISTS lankageo
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE lankageo;


-- ============================================
-- LOCATIONS TABLE
-- Supports administrative levels 1-4
-- ============================================

CREATE TABLE IF NOT EXISTS locations (

    -- Unique administrative identifier
    id VARCHAR(20) PRIMARY KEY,

    -- 1 = Province
    -- 2 = District
    -- 3 = DS Division
    -- 4 = GN Division
    level TINYINT UNSIGNED NOT NULL,

    -- Location names (optional)
    name_en VARCHAR(255) NULL,
    name_local VARCHAR(255) NULL,

    -- Parent location
    parent_id VARCHAR(20),

    -- Additional location information
    postal_codes JSON,

    -- Geographic coordinates
    latitude DECIMAL(10, 7),
    longitude DECIMAL(10, 7),

    -- Record timestamps
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    -- Parent relationship
    CONSTRAINT fk_location_parent
        FOREIGN KEY (parent_id)
        REFERENCES locations(id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,

    -- Valid administrative levels
    CONSTRAINT chk_location_level
        CHECK (level BETWEEN 1 AND 4),

    -- Coordinate validation
    CONSTRAINT chk_location_coordinates
        CHECK (
            (latitude IS NULL AND longitude IS NULL)
            OR
            (
                latitude BETWEEN -90 AND 90
                AND longitude BETWEEN -180 AND 180
            )
        ),

    -- Indexes
    INDEX idx_parent_id (parent_id),
    INDEX idx_level (level),
    INDEX idx_name_en (name_en)

) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_unicode_ci;


-- ============================================
-- UPDATE EXISTING TABLE
-- ============================================

ALTER TABLE locations
MODIFY COLUMN name_en VARCHAR(255) NULL;

ALTER TABLE locations
MODIFY COLUMN name_local VARCHAR(255) NULL;