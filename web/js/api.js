const API_BASE_URL = "http://127.0.0.1:8000";

// Fetch available trips
function getTrips(params = {}) {
    const query = [];

    if (params.origin) {
        query.push(`origin=${encodeURIComponent(params.origin)}`);
    }

    if (params.destination) {
        query.push(`destination=${encodeURIComponent(params.destination)}`);
    }

    if (params.max_fare) {
        query.push(`max_fare=${encodeURIComponent(params.max_fare)}`);
    }

    const url = `${API_BASE_URL}/trips${query.length ? "?" + query.join("&") : ""}`;

    return fetch(url);
}

// Login user
function loginUser(email, password) {
    return fetch(`${API_BASE_URL}/users/login`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ email, password })
    });
}

// Create a booking
function createBooking(tripId, passengerId, fare, token) {
    return fetch(`${API_BASE_URL}/bookings/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`
        },
        body: JSON.stringify({
            trip_id: Number(tripId),
            passenger_id: Number(passengerId),
            booking_seats: 1,
            total_amount: Number(fare),
            status: "confirmed"
        })
    });
}