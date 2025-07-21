// Close suggestion boxes when clicking elsewhere
document.addEventListener('click', function(e) {
    if (!e.target.closest('.suggestion-box') && !e.target.matches('#origin, #destination')) {
        document.getElementById('origin-suggestions').style.display = 'none';
        document.getElementById('destination-suggestions').style.display = 'none';
    }
});

// Show suggestion boxes when focusing on input
document.getElementById('origin').addEventListener('focus', function() {
    if (this.value.length > 1) {
        document.getElementById('origin-suggestions').style.display = 'block';
    }
});

document.getElementById('destination').addEventListener('focus', function() {
    if (this.value.length > 1) {
        document.getElementById('destination-suggestions').style.display = 'block';
    }
});

// Vehicle type selection affecting calculations
document.getElementById('vehicle_type').addEventListener('change', function() {
    // In a real app, this would recalculate fuel estimates
    console.log("Vehicle type changed to:", this.value);
});