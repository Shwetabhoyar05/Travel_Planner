# Coordinates of major Indian cities
# mock_data.py
from geopy.distance import geodesic
import math

CITIES = {
    "Nagpur": {"coords": [21.1458, 79.0882], "state": "Maharashtra"},
    "Pandharpur": {"coords": [17.6792, 75.3310], "state": "Maharashtra"},
    "Mumbai": {"coords": [19.0760, 72.8777], "state": "Maharashtra"},
    "Pune": {"coords": [18.5204, 73.8567], "state": "Maharashtra"},
    "Delhi": {"coords": [28.7041, 77.1025], "state": "Delhi"},
    "Bangalore": {"coords": [12.9716, 77.5946], "state": "Karnataka"}
}

# ... rest of your mock_data.py content ...
# Mock hotels data
HOTELS = {
    "Nagpur": [
        {"name": "Tuli Imperial", "rating": 4.5, "price": 3500, "location": [21.1458, 79.0882], "type": "luxury"},
        {"name": "Radisson Blu", "rating": 4.7, "price": 4500, "location": [21.1358, 79.0982], "type": "luxury"},
        {"name": "Hotel Centre Point", "rating": 3.8, "price": 1800, "location": [21.1258, 79.0782], "type": "mid-range"}
    ],
    "Pandharpur": [
        {"name": "Hotel Pandhari", "rating": 3.8, "price": 1200, "location": [17.6792, 75.3310], "type": "budget"},
        {"name": "Shree Yogi Lodge", "rating": 3.5, "price": 800, "location": [17.6892, 75.3410], "type": "budget"}
    ],
    "Mumbai": [
        {"name": "Taj Mahal Palace", "rating": 4.9, "price": 15000, "location": [18.9217, 72.8332], "type": "luxury"},
        {"name": "Trident Nariman Point", "rating": 4.7, "price": 10000, "location": [18.9317, 72.8432], "type": "luxury"}
    ]
}

# Mock petrol pumps data
PETROL_PUMPS = {
    "Nagpur": [
        {"name": "HP Petrol Pump", "location": [21.1558, 79.0782], "brand": "HP"},
        {"name": "Bharat Petroleum", "location": [21.1658, 79.0682], "brand": "BP"}
    ],
    "Pandharpur": [
        {"name": "Indian Oil", "location": [17.6692, 75.3210], "brand": "IOC"},
        {"name": "Reliance Petrol", "location": [17.6592, 75.3110], "brand": "Reliance"}
    ]
}

# Mock weather data
def get_weather(city, date):
    """Generate consistent mock weather based on city and date"""
    base_temp = {
        "Nagpur": 35,
        "Pandharpur": 32,
        "Mumbai": 30,
        "Pune": 31,
        "Delhi": 38,
        "Bangalore": 28
    }.get(city, 30)
    
    # Add some variation based on date
    day_of_year = date.timetuple().tm_yday
    temp_variation = 5 * math.sin(day_of_year / 30)
    temp = base_temp + temp_variation
    
    # Weather types cycle predictably
    weather_types = ["Sunny", "Partly Cloudy", "Cloudy", "Rainy"]
    weather = weather_types[day_of_year % 4]
    
    return {
        "condition": weather,
        "temperature": round(temp, 1),
        "icon": weather.lower().replace(" ", "-")
    }

# Mock traffic data
def get_traffic(origin, destination):
    """Generate mock traffic data based on cities"""
    big_cities = ["Mumbai", "Delhi", "Bangalore"]
    if origin in big_cities or destination in big_cities:
        return "high"
    elif origin == "Pune" or destination == "Pune":
        return "moderate"
    return "low"

# Mock route generation
def generate_route(origin, destination):
    """Generate a mock route with intermediate points"""
    origin_coords = CITIES[origin]["coords"]
    dest_coords = CITIES[destination]["coords"]
    
    # Simple interpolation for mock route points
    route_points = [origin_coords]
    steps = 5
    for i in range(1, steps):
        lat = origin_coords[0] + (dest_coords[0] - origin_coords[0]) * i/steps
        lon = origin_coords[1] + (dest_coords[1] - origin_coords[1]) * i/steps
        route_points.append([lat, lon])
    route_points.append(dest_coords)
    
    return route_points