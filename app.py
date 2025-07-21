
from flask import Flask, render_template, request, jsonify
from datetime import datetime
from geopy.distance import geodesic
from mock_data import CITIES, HOTELS, PETROL_PUMPS, get_weather, get_traffic, generate_route

app = Flask(__name__)


def calculate_route_details(origin, destination):
    """Calculate route details using mock data"""
    origin_coords = CITIES[origin]["coords"]
    dest_coords = CITIES[destination]["coords"]
    
    # Calculate straight-line distance (in real app would use road distance)
    distance = geodesic(origin_coords, dest_coords).km
    
    # Estimated values
    fuel_required = round(distance / 15, 2)  # Assuming 15 kmpl mileage
    fuel_cost = round(fuel_required * 100, 2)  # Assuming ₹100 per liter
    
    # Time estimation (assuming average speed of 60 kmph)
    time_hours = distance / 60
    hours = int(time_hours)
    minutes = int((time_hours - hours) * 60)
    time_estimate = f"{hours}h {minutes}m"
    
    return {
        "distance": round(distance, 2),
        "fuel_required": fuel_required,
        "fuel_cost": fuel_cost,
        "time_estimate": time_estimate,
        "toll_cost": round(distance * 2, 2),  # ₹2 per km as toll
        "total_cost": round(fuel_cost + (distance * 2), 2),
        "route_points": generate_route(origin, destination)
    }


@app.route('/')
def index():
    # Create a simplified cities dictionary for JavaScript
    cities_js = {city: {"coords": data["coords"], "state": data["state"]} 
                for city, data in CITIES.items()}
    return render_template('index.html', 
                         cities=list(CITIES.keys()),
                         cities_js=cities_js)

# ... rest of your route functions ...

# ... rest of your app.py code remains the same ...

@app.route('/plan', methods=['POST'])
def plan_route():
    origin = request.form.get('origin')
    destination = request.form.get('destination')
    travel_date = datetime.strptime(request.form.get('travel_date'), "%Y-%m-%d")
    
    if origin not in CITIES or destination not in CITIES:
        return "Invalid cities selected", 400
    
    # Calculate route details
    route_details = calculate_route_details(origin, destination)
    
    # Get nearby points of interest
    hotels = HOTELS.get(origin, []) + HOTELS.get(destination, [])
    petrol_pumps = PETROL_PUMPS.get(origin, []) + PETROL_PUMPS.get(destination, [])
    
    # Get weather forecast
    weather = get_weather(destination, travel_date)
    
    # Get traffic level
    traffic_level = get_traffic(origin, destination)
    
    return render_template('results.html', 
                         origin=origin,
                         destination=destination,
                         travel_date=travel_date.strftime("%Y-%m-%d"),
                         route_details=route_details,
                         hotels=hotels,
                         petrol_pumps=petrol_pumps,
                         weather=weather,
                         traffic_level=traffic_level,
                         origin_coords=CITIES[origin]["coords"],
                         destination_coords=CITIES[destination]["coords"])

@app.route('/api/cities')
def search_cities():
    query = request.args.get('q', '').lower()
    results = [city for city in CITIES.keys() if query in city.lower()]
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)