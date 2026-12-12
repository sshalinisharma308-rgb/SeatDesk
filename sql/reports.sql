-- SeatDesk SQL Reports

-- Report 1: Total trips by route
SELECT
    origin,
    destination,
    COUNT(*) AS total_trips
FROM routes
JOIN trips ON routes.id = trips.route_id
GROUP BY origin, destination
ORDER BY origin, destination;


-- Report 2: Occupancy report for each trip
SELECT
    t.id AS trip_id,
    r.origin,
    r.destination,
    t.total_seats,
    COALESCE(SUM(
        CASE
            WHEN b.status IN ('held', 'confirmed', 'boarded', 'completed')
            THEN b.seats
            ELSE 0
        END
    ), 0) AS occupied_seats
FROM trips t
JOIN routes r ON r.id = t.route_id
LEFT JOIN bookings b ON b.trip_id = t.id
GROUP BY
    t.id,
    r.origin,
    r.destination,
    t.total_seats
ORDER BY t.id;


-- Report 3: Booking count by status
SELECT
    status,
    COUNT(*) AS total_bookings
FROM bookings
GROUP BY status
ORDER BY status;


-- Report 4: Ledger totals by entry type
SELECT
    entry_type,
    SUM(amount_inr) AS total_amount
FROM ledger
GROUP BY entry_type
ORDER BY entry_type;


-- Report 5: Total bookings by passenger
SELECT
    u.id,
    u.full_name,
    COUNT(b.id) AS total_bookings
FROM users u
LEFT JOIN bookings b ON b.passenger_id = u.id
WHERE u.role = 'passenger'
GROUP BY
    t.id,
    r.origin.
    r.destination,
    t.total_seats
ORDER BY t.id;