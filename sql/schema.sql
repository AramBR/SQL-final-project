CREATE TABLE IF NOT EXISTS hosts (
    host_id   INTEGER PRIMARY KEY, host_name TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS neighbourhoods (
    neighbourhood_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    neighbourhood       TEXT    NOT NULL,
    neighbourhood_group TEXT    NOT NULL,
    UNIQUE (neighbourhood, neighbourhood_group)
);

CREATE TABLE IF NOT EXISTS listings (
    id               INTEGER PRIMARY KEY,
    name             TEXT    NOT NULL,
    host_id          INTEGER NOT NULL,
    neighbourhood_id INTEGER NOT NULL,
    latitude         REAL    NOT NULL,
    longitude        REAL    NOT NULL,
    room_type        TEXT    NOT NULL,
    price            REAL    NOT NULL,
    minimum_nights   INTEGER NOT NULL,
    availability_365 INTEGER NOT NULL,
    FOREIGN KEY (host_id)          REFERENCES hosts (host_id),
    FOREIGN KEY (neighbourhood_id) REFERENCES neighbourhoods (neighbourhood_id)
);

CREATE TABLE IF NOT EXISTS reviews (
    listing_id                    INTEGER PRIMARY KEY,
    number_of_reviews             INTEGER,
    last_review                   TEXT,
    reviews_per_month             REAL,
    calculated_host_listings_count INTEGER,
    FOREIGN KEY (listing_id) REFERENCES listings (id)
);
