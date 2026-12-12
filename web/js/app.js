const loginForm = document.getElementById("login-form");
const searchForm = document.getElementById("search-form");
const message = document.getElementById("message");
const tripList = document.getElementById("trip-list");

function showMessage(text) {
    message.textContent = text;
}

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
        departure.textContent = trip.departure_at;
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

        card.appendChild(bookButton);
        tripList.appendChild(card);
    });
}

function searchTrips(updateMessage = true) {
    const origin = document.getElementById("origin").value.trim();
    const destination = document.getElementById("destination").value.trim();
    const maxFare = document.getElementById("max-fare").value.trim();

    if (maxFare !== "" &&
        (!/^\d+$/.test(maxFare) || Number(maxFare) <= 0)) {
        showMessage("Max fare must be a positive whole number");
        return Promise.resolve();
    }

    return getTrips({
        origin,
        destination,
        max_fare: maxFare
    })
    .then(res => res.json())
    .then(data => {
        const trips = data.items ?? data;
        displayTrips(trips);

        if (updateMessage) {
            showMessage(`${data.total ?? trips.length} trips found`);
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
            data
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
                typeof result.data.detail === "string"
                    ? result.data.detail
                    : "Login failed"
            );
        }
    })
    .catch(() => showMessage("Could not reach SeatDesk"));
});

// Exactly one click listener for booking
tripList.addEventListener("click", event => {
    const button = event.target;

    if (!button.classList.contains("book-btn")) {
        return;
    }

    const token = localStorage.getItem("seatdesk_token");

    if (!token) {
        showMessage("Please log in first");
        return;
    }

    const tripId = button.dataset.tripId;

    createBooking(tripId, token)
    .then(res =>
        res.json().then(data => ({
            status: res.status,
            data
        }))
    )
    .then(result => {
        if (result.status === 201) {
            return searchTrips(false).then(() => {
                showMessage(
                    `Seat held: booking #${result.data.id}, INR ${result.data.amount_inr}`
                );
            });
        }

        showMessage(
            typeof result.data.detail === "string"
                ? result.data.detail
                : "Booking failed"
        );
    })
    .catch(() => showMessage("Could not reach SeatDesk"));
});