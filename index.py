python
import pandas as pd
import folium

# Load dataset (replace 'your_dataset.xlsx' with actual file path)
df = pd.read_excel("Address (1)_Address_part_1_0.xlsx")

# Filter for records with valid latitude and longitude
df = df.dropna(subset=['Latitude', 'Longitude'])

# Create a map centered on Abu Dhabi
map_abudhabi = folium.Map(location=[24.4539, 54.3773], zoom_start=10)

# Add markers for each business
for index, row in df.iterrows():
    folium.Marker(
        location=[row['Latitude'], row['Longitude']],
        popup=f"Business License: {row['License Number']}\nCity: {row['City Name']}\nAddress: {row['Address']}",
    ).add_to(map_abudhabi)

# Save the map to an HTML file
map_abudhabi.save("business_distribution_map.html")
