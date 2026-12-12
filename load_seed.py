import bcrypt

from app.database.connection import Base, engine, SessionLocal
from app.models import User, Route, Trip, Booking, Ledger
from seed_data import build, DEMO_PASSWORD

# Recreate database tables
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

data = build()
db = SessionLocal()

try:
    # 1. Insert users with hashed passwords
    password_hash = bcrypt.hashpw(
        DEMO_PASSWORD.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    db.add_all([
        User(
            id=u["id"],
            email=u["email"],
            password_hash=password_hash,
            full_name=u["full_name"],
            role=u["role"]
        )
        for u in data["users"]
    ])
    db.flush()

    # 2. Insert routes
    db.add_all([
        Route(**r) for r in data["routes"]
    ])
    db.flush()

    # 3. Insert trips
    db.add_all([
        Trip(**t) for t in data["trips"]
    ])
    db.flush()

    # 4. Insert bookings
    db.add_all([
        Booking(**b) for b in data["bookings"]
    ])
    db.flush()

    # 5. Insert ledger entries
    db.add_all([
        Ledger(**entry) for entry in data["ledger"]
    ])

    db.commit()

    print(
        "loaded: users=20 routes=10 trips=50 "
        "bookings=110 ledger=102"
    )

except Exception as error:
    db.rollback()
    print("Error:", error)
    raise

finally:
    db.close()
