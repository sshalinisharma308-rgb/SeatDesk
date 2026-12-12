from sqlalchemy import text
from sqlalchemy.orm import Session


def get_report_1(db: Session):
    return db.execute(text("""
        SELECT origin, destination, COUNT(*) AS total_trips
        FROM routes
        JOIN trips ON routes.id = trips.route_id
        GROUP BY origin, destination
        ORDER BY origin, destination
    """)).mappings().all()


def get_report_2(db: Session):
    return db.execute(text("""
        SELECT t.id AS trip_id,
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
        GROUP BY t.id
        ORDER BY t.id
    """)).mappings().all()


def get_report_3(db: Session):
    return db.execute(text("""
        SELECT status, COUNT(*) AS total_bookings
        FROM bookings
        GROUP BY status
        ORDER BY status
    """)).mappings().all()


def get_report_4(db: Session):
    return db.execute(text("""
        SELECT entry_type, SUM(amount_inr) AS total_amount
        FROM ledger
        GROUP BY entry_type
        ORDER BY entry_type
    """)).mappings().all()


def get_report_5(db: Session):
    return db.execute(text("""
        SELECT u.id, u.full_name, COUNT(b.id) AS total_bookings
        FROM users u
        LEFT JOIN bookings b ON b.passenger_id = u.id
        WHERE u.role = 'passenger'
        GROUP BY u.id, u.full_name
        ORDER BY total_bookings DESC, u.id
    """)).mappings().all()