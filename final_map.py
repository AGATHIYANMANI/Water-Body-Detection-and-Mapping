
import geopandas as gpd
import folium
from folium.plugins import Fullscreen, MeasureControl
from pathlib import Path

print("Loading geographic data...", flush=True)

water = gpd.read_file(
    "outputs/clipped_water_bodies.gpkg"
)

district = gpd.read_file(
    "outputs/study_area.gpkg"
)

# Calculate areas
crs = district.estimate_utm_crs()

water = water.to_crs(crs)

water["area_hectares"] = (
    water.geometry.area / 10000
).round(2)

water["water_id"] = range(1, len(water) + 1)

# Simplify for web display
water["geometry"] = water.geometry.simplify(
    tolerance=10,
    preserve_topology=True
)

# Convert to geographic coordinates
water = water.to_crs(epsg=4326)
district = district.to_crs(epsg=4326)

minx, miny, maxx, maxy = district.total_bounds

print("Creating map...", flush=True)

m = folium.Map(
    location=[
        (miny + maxy) / 2,
        (minx + maxx) / 2
    ],
    zoom_start=11,
    tiles=None,
    prefer_canvas=True
)

# Satellite background
folium.TileLayer(
    tiles=(
        "https://server.arcgisonline.com/"
        "ArcGIS/rest/services/World_Imagery/"
        "MapServer/tile/{z}/{y}/{x}"
    ),
    attr="Esri World Imagery",
    name="Satellite Imagery"
).add_to(m)

# District boundary
folium.GeoJson(
    district,
    name="District Boundary",
    style_function=lambda feature: {
        "color": "yellow",
        "weight": 3,
        "fillOpacity": 0
    }
).add_to(m)

# Water body polygons
folium.GeoJson(
    water[["water_id", "area_hectares", "geometry"]],
    name="Detected Water Bodies",
    style_function=lambda feature: {
        "color": "#0066FF",
        "fillColor": "#00BFFF",
        "weight": 1,
        "fillOpacity": 0.5
    },
    tooltip=folium.GeoJsonTooltip(
        fields=["water_id", "area_hectares"],
        aliases=["Water Body ID:", "Area (hectares):"]
    )
).add_to(m)

# Additional map tools
Fullscreen().add_to(m)
MeasureControl().add_to(m)
folium.LayerControl().add_to(m)

m.fit_bounds([
    [miny, minx],
    [maxy, maxx]
])

# Save final map
Path("maps").mkdir(exist_ok=True)

m.save("maps/final_water_map.html")

print("Final map created successfully!")
print("Saved: maps/final_water_map.html")
