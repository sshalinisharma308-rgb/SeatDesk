const loginForm = document.getElementById("login-form");
const searchForm = document.getElementById("search-form");
const message = document.getElementById("message");
const tripList = document.getElementById("trip-list");

function showMessage(text) {
    message.textContent = text;
}

// Display trips
function displayTrips(trips) {
    tripList.replaceChildren();

    if (trips.length === 0) {
        const empty = document.createElement("p");
        empty.className = "empty";
        empty.textContent = "No trips found";
        tripList.appendChild(empty);
        return;
    }

    trips.forEach(trip => {
        const card = document.createElement("article");
        card.className = "trip-card";

        const title = document.createElement("h3");
        title.textContent = `${trip.origin} to ${trip.destination}`;
        card.appendChild(title);

        const operator = document.createElement("p");
        operator.textContent = `${trip.operator} - ${trip.bus_type}`;
        card.appendChild(operator);

        const departure = document.createElement("p");
        departure.textContent = trip.departure_time;
        card.appendChild(departure);

        const fare = document.createElement("p");
        fare.textContent = `INR ${trip.fare_inr}`;
        card.appendChild(fare);

        const seats = document.createElement("p");
        seats.textContent = `${trip.seats_left} seats left`;
        card.appendChild(seats);

        const bookButton = document.createElement("button");
        bookButton.className = "book-btn";
        bookButton.textContent = "Book Now";
        bookButton.dataset.tripId = trip.id;
        bookButton.dataset.fare = trip.fare_inr;

        card.appendChild(bookButton);
        tripList.appendChild(card);
    });
}

// Search trips
function searchTrips(updateMessage = true) {
    const origin = document.getElementById("origin").value.trim();
    const destination = document.getElementById("destination").value.trim();
    const maxFare = document.getElementById("max-fare").value.trim();

    if (
        maxFare !== "" &&
        (!/^\d+$/.test(maxFare) || Number(maxFare) <= 0)
    ) {
        showMessage("Max fare must be a positive whole number");
        return;
    }

    getTrips({
        origin: origin,
        destination: destination,
        max_fare: maxFare
    })
        .then(res => res.json())
        .then(trips => {
            displayTrips(trips);

            if (updateMessage) {
                showMessage(`${trips.length} trips found`);
            }
        })
        .catch(() => {
            showMessage("Could not reach SeatDesk");
        });
}

// Load trips when page opens
searchTrips();

// Search form
searchForm.addEventListener("submit", event => {
    event.preventDefault();
    searchTrips();
});

// Login form
loginForm.addEventListener("submit", event => {
    event.preventDefault();

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;

    loginUser(email, password)
        .then(res =>
            res.json().then(data => ({
                status: res.status,
                data: data
            }))
        )
        .then(result => {
            if (result.status === 200) {
                localStorage.setItem(
                    "seatdesk_token",
                    result.data.access_token
                );

                showMessage(`Logged in as ${email}`);
            } else {
                showMessage(
                    result.status === 401
                        ? "Wrong email or password"
                        : typeof result.data.detail === "string"
                            ? result.data.detail
                            : "Login failed"
                );
            }
        })
        .catch(() => {
            showMessage("Could not reach SeatDesk");
        });
});

// One click listener for booking buttons
tripList.addEventListener("click", event => {
    const button = event.target;

    if (!button.classList.contains("book-btn")) {
        return;
    }

    const tripId = button.dataset.tripId;
    const token = localStorage.getItem("seatdesk_token");

    if (!token) {
        showMessage("Please log in first");
        return;
    }

    const payload = JSON.parse(
        atob(token.split(".")[1].replace(/-/g, "+").replace(/_/g, "/"))
    );

    const passengerId = Number(payload.sub);
    const fare = Number(button.dataset.fare);

    createBooking(tripId, passengerId, fare, token)
        .then(res =>
            res.json().then(data => ({
                status: res.status,
                data: data
            }))
        )
        .then(result => {
            if (result.status === 200 || result.status === 201) {
                showMessage(
                    `Seat held: booking #${result.data.id}, INR ${result.data.total_amount}`
                );

                searchTrips(false);
            } else {
                showMessage(
                    typeof result.data.detail === "string"
                        ? result.data.detail
                        : "Booking failed"
                );
            }
        })
        .catch(() => {
            showMessage("Could not reach SeatDesk");
        });
});
