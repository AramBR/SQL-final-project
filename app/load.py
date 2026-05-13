def load(data: dict, conn) -> None:
    cursor = conn.cursor()

    # hosts
    cursor.executemany(
        """
        INSERT INTO hosts (host_id, host_name)
        VALUES (%(host_id)s, %(host_name)s)
        ON CONFLICT (host_id) DO NOTHING
        """,
        data["hosts"],
    )
    print("hosts loaded")

    # neighborhoods
    cursor.executemany(
        """
        INSERT INTO neighbourhoods (neighbourhood, neighbourhood_group)
        VALUES (%(neighbourhood)s, %(neighbourhood_group)s)
        ON CONFLICT (neighbourhood, neighbourhood_group) DO NOTHING
        """,
        data["neighbourhoods"],
    )
    print("neighborhoods loaded")

    cursor.execute(
        "SELECT neighbourhood_id, neighbourhood, neighbourhood_group FROM neighbourhoods"
    )
    nbhd_lookup = {(row[1], row[2]): row[0] for row in cursor.fetchall()}

    # listings
    listing_rows = [
        {
            "id": l["id"],
            "name": l["name"],
            "host_id": l["host_id"],
            "neighbourhood_id": nbhd_lookup[l["nbhd_key"]],
            "latitude": l["latitude"],
            "longitude": l["longitude"],
            "room_type": l["room_type"],
            "price": l["price"],
            "minimum_nights": l["minimum_nights"],
            "availability_365": l["availability_365"],
        }
        for l in data["listings"]
    ]

    cursor.executemany(
        """
        INSERT INTO listings
            (id, name, host_id, neighbourhood_id,
             latitude, longitude, room_type,
             price, minimum_nights, availability_365)
        VALUES
            (%(id)s, %(name)s, %(host_id)s, %(neighbourhood_id)s,
             %(latitude)s, %(longitude)s, %(room_type)s,
             %(price)s, %(minimum_nights)s, %(availability_365)s)
        ON CONFLICT (id) DO NOTHING
        """,
        listing_rows,
    )
    print("listings loaded")

    # reviews
    cursor.executemany(
        """
        INSERT INTO reviews
            (listing_id, number_of_reviews, last_review,
             reviews_per_month, calculated_host_listings_count)
        VALUES
            (%(listing_id)s, %(number_of_reviews)s, %(last_review)s,
             %(reviews_per_month)s, %(calculated_host_listings_count)s)
        ON CONFLICT (listing_id) DO NOTHING
        """,
        data["reviews"],
    )
    print("reviews loaded")

    conn.commit()
    print("data loading done")
