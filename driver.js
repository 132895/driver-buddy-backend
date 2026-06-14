async function completeRide() {

  const bookingId = document.getElementById("bookingId").value;

  if (!bookingId) {
    alert("Enter Booking ID");
    return;
  }

  try {
    const response = await fetch(`http://127.0.0.1:8000/bookings/${bookingId}/complete`, {
      method: "PUT"
    });

    const result = await response.json();

    document.getElementById("status").innerText = "✅ Ride Completed";

  } catch (error) {
    document.getElementById("status").innerText = "❌ Error";
  }
}