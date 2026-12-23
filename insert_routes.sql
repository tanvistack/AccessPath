
INSERT INTO RouteSegments
(
    start_location_id,
    end_location_id,
    distance,
    stairs,
    ramp,
    uneven_surface,
    steep,
    blocked
)
SELECT
    s.location_id,
    d.location_id,
    1500,
    0,
    1,
    0,
    0,
    0
FROM Locations s
JOIN Locations d
WHERE s.name = 'College'
AND d.name = 'Hospital'
AND NOT EXISTS (
    SELECT 1
    FROM RouteSegments rs
    WHERE
        (rs.start_location_id = s.location_id
         AND rs.end_location_id = d.location_id)
        OR
        (rs.start_location_id = d.location_id
         AND rs.end_location_id = s.location_id)
);
