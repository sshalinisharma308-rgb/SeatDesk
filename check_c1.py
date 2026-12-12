from seed_data import build
from app.routers.algo import (
    merge_sorted,
    second_highest_fare,
    duplicate_bookings,
    pairs_for_budget_nested,
    pairs_for_budget_hashed,
)

data = build()
fares = [t["fare_inr"] for t in data["trips"]]

print("Trips:", len(fares))
print("Second highest:", second_highest_fare(fares))
print("Duplicates:", duplicate_bookings(data["bookings"]))

print("Nested 1000:", pairs_for_budget_nested(fares, 1000))
print("Hashed 1000:", pairs_for_budget_hashed(fares, 1000))
print("Nested 1500:", pairs_for_budget_nested(fares, 1500))
print("Hashed 1500:", pairs_for_budget_hashed(fares, 1500))