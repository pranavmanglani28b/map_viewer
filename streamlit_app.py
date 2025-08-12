import streamlit as st
import pydeck as pdk
from geopy.geocoders import Nominatim

st.set_page_config(page_title="3D Map Visualizer", layout="wide")
st.title("🌍 3D Map Visualizer")

# User input for location
location_input = st.text_input("Enter a location (e.g., New York, Paris, Tokyo)", "New York")

# Geocode location to get coordinates
geolocator = Nominatim(user_agent="3d-map-app")
try:
    location = geolocator.geocode(location_input)
except:
    location = None

if location:
    lat, lon = location.latitude, location.longitude

    st.write(f"📍 Showing location: **{location.address}**")
    
    # Create 3D map view
    view_state = pdk.ViewState(
        latitude=lat,
        longitude=lon,
        zoom=14,
        pitch=60,   # Tilt for 3D effect
    )

    # Layer for 3D buildings
    buildings_layer = pdk.Layer(
        "HexagonLayer",
        data=[{"lat": lat, "lon": lon}],
        get_position='[lon, lat]',
        radius=200,
        elevation_scale=50,
        elevation_range=[0, 1000],
        extruded=True,
        pickable=True,
    )

    # Render map
    st.pydeck_chart(pdk.Deck(
        map_style="mapbox://styles/mapbox/satellite-streets-v11",
        initial_view_state=view_state,
        layers=[buildings_layer],
    ))
else:
    st.error("❌ Location not found. Try a different name.")
