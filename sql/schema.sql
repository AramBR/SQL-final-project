CREATE TABLE IF NOT EXISTS hosts (
    host_id   INTEGER PRIMARY KEY,
    host_name TEXT    NOT NULL
);
 
-- autoincrement only for sqlite, serial for postgres
CREATE TABLE IF NOT EXISTS neighbourhoods (
    neighbourhood_id    SERIAL PRIMARY KEY,
    neighbourhood       TEXT   NOT NULL,
    neighbourhood_group TEXT   NOT NULL,
    UNIQUE (neighbourhood, neighbourhood_group)
);
 
CREATE TABLE IF NOT EXISTS listings (
    id               INTEGER PRIMARY KEY,
    name             TEXT    NOT NULL,
    host_id          INTEGER NOT NULL REFERENCES hosts (host_id),
    neighbourhood_id INTEGER NOT NULL REFERENCES neighbourhoods (neighbourhood_id),
    latitude         NUMERIC(9, 6) NOT NULL,
    longitude        NUMERIC(9, 6) NOT NULL,
    room_type        TEXT    NOT NULL,
    price            NUMERIC(10, 2) NOT NULL,
    minimum_nights   INTEGER NOT NULL,
    availability_365 INTEGER NOT NULL
);
 
CREATE TABLE IF NOT EXISTS reviews (
    listing_id                     INTEGER PRIMARY KEY REFERENCES listings (id),
    number_of_reviews              INTEGER,
    last_review                    DATE,
    reviews_per_month              NUMERIC(6, 2),
    calculated_host_listings_count INTEGER
);
