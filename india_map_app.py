import streamlit as st
import folium
from folium.plugins import MarkerCluster
from streamlit_folium import st_folium
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter

st.set_page_config(page_title="India Locations Map", layout="wide")

st.title("📍 India City Map Plotter")
st.write("This app plots the locations of major cities across India.")

# 1. List of cities
cities = [
    "Mumbai", "Delhi", "Vijayawada", "Rewa", "Bangalore", "Hyderabad", "Lucknow",
    "Nagpur", "Gorakhpur", "Nasik", "Varanasi", "Pune", "Mau", "Karimnagar",
    "Azamgarh", "Chennai", "Goa", "Prayagraj", "Kolkata", "Jaunpur", "Ayodhya",
    "Ranchi", "Jabalpur", "Guntur", "Visakhapatnam", "Guwahati", "Ahmedabad",
    "Ahilyanagar", "Raipur", "Ghazipur", "Agra", "Tirupathi", "Dehradun",
    "Kanpur", "Chandigarh", "Nizamabad", "Samastipur", "Bhubaneshwar",
    "Mahabubnagar", "Patna", "Kakinada", "Jaipur", "Mangalore", "Indore",
    "Warangal", "Surat", "Ongole", "Eluru", "Kolhapur", "Hissar", "Rajahmundry",
    "Chandauli", "Karnal", "Jalandhar", "Khammam", "Kalaburagi", "Meerut",
    "Kochi", "Gwalior", "Kurnool", "Durgapur", "Bhopal", "Muzaffarnagar",
    "Udupi", "Belagavi", "Ludhiana", "Mysore", "Amravati", "Siliguri",
    "Bhimavaram", "Siddipet", "Rajkot", "Anantapur", "Baroda", "Vizianagaram",
    "Srikakulam", "Bareilly", "Kozhikode", "Dhanbad", "Nellore", "Gaya",
    "Bhagalpur", "Berhampur", "Sambalpur", "Udaipur", "Machilipatnam",
    "Narasaraopeta", "Thrissur", "Jodhpur", "Hubballi", "Coimbatore",
    "Cuttack", "Kota", "Amritsar", "Junagadh", "Balasore", "Kancheepuram",
    "Narmadapuram", "Anand", "Ballari", "Kadapa", "Kollam", "Rayagada",
    "Kottayam", "Tirunelveli", "Hassan", "Salem", "Mehsana", "Bathinda",
    "Madurai", "Bilaspur", "Thiruvananthpuram", "Shivamogga", "Tiruchirapalli",
    "Tiruppur", "Haldwani", "Jorhat", "Shimla"
]

st.write("Geocoding cities… *(first run may take 1–2 minutes)*")

# 2. Map base
m = folium.Map(location=[20.5937, 78.9629], zoom_start=5)
marker_cluster = MarkerCluster().add_to(m)

# 3. Geocoder
geolocator = Nominatim(user_agent="india_map_plotter")
geocode = RateLimiter(geolocator.geocode, min_delay_seconds=1)

# 4. Plot all cities
for city in cities:
    location = geocode(f"{city}, India")
    if location:
        folium.Marker(
            [location.latitude, location.longitude],
            popup=city,
            tooltip=city,
        ).add_to(marker_cluster)

# 5. Display map
st_folium(m, width=900, height=550)
