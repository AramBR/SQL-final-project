SELECT
    n.neighbourhood,
    n.neighbourhood_group,
    ROUND(AVG(l.price), 2)            AS avg_price,
    ROUND(AVG(r.reviews_per_month), 2) AS avg_reviews_per_month,
    COUNT(l.id)                        AS total_listings
FROM listings l
JOIN neighbourhoods n ON l.neighbourhood_id = n.neighbourhood_id
JOIN reviews r       ON l.id = r.listing_id
GROUP BY n.neighbourhood, n.neighbourhood_group
HAVING AVG(r.reviews_per_month) < 1 AND AVG(l.price) > 150
ORDER BY avg_price DESC
LIMIT 20;


SELECT
    MIN(price)                            AS min_price,
    MAX(price)                            AS max_price,
    ROUND(AVG(price), 2)                  AS avg_price,
FROM listings;


SELECT
    n.neighbourhood_group,
    ROUND(AVG(l.price), 2)   AS avg_price,
    COUNT(l.id)              AS total_listings
FROM listings l
JOIN neighbourhoods n ON l.neighbourhood_id = n.neighbourhood_id
GROUP BY n.neighbourhood_group
ORDER BY avg_price DESC;


SELECT
    h.host_name,
    COUNT(l.id) AS total_listings
FROM listings l
JOIN hosts h ON l.host_id = h.host_id
GROUP BY h.host_id, h.host_name
ORDER BY total_listings DESC
LIMIT 15;

SELECT
    n.neighbourhood_group,
    n.neighbourhood,
    ROUND(AVG(l.price), 2)                                               AS avg_price,
    RANK() OVER (PARTITION BY n.neighbourhood_group ORDER BY AVG(l.price) DESC) AS price_rank
FROM listings l
JOIN neighbourhoods n ON l.neighbourhood_id = n.neighbourhood_id
GROUP BY n.neighbourhood_group, n.neighbourhood
ORDER BY n.neighbourhood_group, price_rank;
