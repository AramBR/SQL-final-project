from datetime import date


def _int(val):
    try:
        return int(val)
    except (ValueError, TypeError):
        return None


def _float(val):
    try:
        return float(val)
    except (ValueError, TypeError):
        return None


def _str(val):
    val = val.strip() if val else None
    return val if val else None


def _date(val):
    val = _str(val)
    if not val:
        return None
    try:
        return date.fromisoformat(val)  # YYYY-MM-DD
    except ValueError:
        return None


def transform(raw_rows: list[dict[str, list]]) -> dict:
    """
    {
        "hosts":          list of unique host dicts,
        "neighbourhoods": list of unique neighbourhood dicts,
        "listings":       list of listing dicts,
        "reviews":        list of review dicts,
    }
    """
    hosts: dict[int, dict] = {}
    neighbourhoods: dict[tuple, dict] = {}
    listings = []
    reviews = []

    for row in raw_rows:
        host_id = _int(row["host_id"])
        host_name = _str(row["host_name"]) or "UNKNOWN"

        if host_id not in hosts:
            hosts[host_id] = {"host_id": host_id, "host_name": host_name}

        neighbourhood = _str(row["neighbourhood"])
        neighbourhood_group = _str(row["neighbourhood_group"])
        nbhd_key = (neighbourhood, neighbourhood_group)

        if nbhd_key not in neighbourhoods:
            neighbourhoods[nbhd_key] = {
                "neighbourhood": neighbourhood,
                "neighbourhood_group": neighbourhood_group,
            }

        listings.append(
            {
                "id": _int(row["id"]),
                "name": _str(row["name"]) or "UNKNOWN",
                "host_id": host_id,
                "nbhd_key": nbhd_key,
                "latitude": _float(row["latitude"]),
                "longitude": _float(row["longitude"]),
                "room_type": _str(row["room_type"]),
                "price": _float(row["price"]),
                "minimum_nights": _int(row["minimum_nights"]),
                "availability_365": _int(row["availability_365"]),
            }
        )

        reviews.append(
            {
                "listing_id": _int(row["id"]),
                "number_of_reviews": _int(row["number_of_reviews"]),
                "last_review": _date(row["last_review"]),
                "reviews_per_month": _float(row["reviews_per_month"]),
                "calculated_host_listings_count": _int(row["calculated_host_listings_count"]),
            }
        )

    return {
        "hosts": list(hosts.values()),
        "neighbourhoods": list(neighbourhoods.values()),
        "listings": listings,
        "reviews": reviews,
    }
