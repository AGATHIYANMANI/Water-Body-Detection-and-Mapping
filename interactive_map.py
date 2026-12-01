
import geopandas as gpd
import folium
from pathlib import Path

# 1. Read water body data
print("Reading water body data...", flush=True)

gdf = gpd.read_file("outputs/clipped_water_bodies.gpkg")

if gdf.empty:
    raise ValueError("No water bodies found!")

# 2. Calculate area
print("Calculating water body areas...", flush=True)

gdf = gdf.to_crs(gdf.estimate_utm_crs())

gdf["area_hectares"] = (
    gdf.geometry.area / 10000
)

gdf["water_id"] = range(1, len(gdf) + 1)

# 3. Remove very small polygons for display
print("Filtering small polygons...", flush=True)

original_count = len(gdf)

gdf = gdf[gdf["area_hectares"] >= 0.1].copy()

if gdf.empty:
    raise ValueError("No polygons remain after filtering.")

print("Original polygons:", original_count)
print("Remaining polygons:", len(gdf))

# Round area values
gdf["area_hectares"] = gdf["area_hectares"].round(2)

# 4. Simplify boundaries for faster display
print("Simplifying boundaries...", flush=True)

gdf["geometry"] = gdf.geometry.simplify(
    tolerance=10,
    preserve_topology=True
)

# 5. Convert to latitude and longitude
map_gdf = gdf.to_crs(epsg=4326)

minx, miny, maxx, maxy = map_gdf.total_bounds

center_lat = (miny + maxy) / 2
center_lon = (minx + maxx) / 2

# 6. Create map without OpenStreetMap
print("Creating satellite map...", flush=True)

m = folium.Map(
    location=[center_lat, center_lon],
    zoom_start=10,
    tiles=None,
    prefer_canvas=True
)

# Add satellite imagery
folium.TileLayer(
    tiles=(
        "https://server.arcgisonline.com/"
        "ArcGIS/rest/services/World_Imagery/"
        "MapServer/tile/{z}/{y}/{x}"
    ),
    attr="Esri World Imagery",
    name="Satellite Imagery",
    overlay=False,
    control=True,
    show=True
).add_to(m)

# 7. Add detected water bodies
print("Adding water polygons...", flush=True)

folium.GeoJson(
    map_gdf[[
        "water_id",
        "area_hectares",
        "geometry"
    ]],
    name="Detected Water Bodies",

    style_function=lambda feature: {
        "fillColor": "#00BFFF",
        "color": "#0066FF",
        "weight": 0.5,
        "fillOpacity": 0.35
    },

    tooltip=folium.GeoJsonTooltip(
        fields=["water_id", "area_hectares"],
        aliases=[
            "Water Body ID:",
            "Area (hectares):"
        ]
    )
).add_to(m)

# 8. Adjust map view
m.fit_bounds([
    [miny, minx],
    [maxy, maxx]
])

# Add layer control
folium.LayerControl().add_to(m)

# 9. Save final map
output_folder = Path("maps")
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "water_body_map.html"

print("Saving map...", flush=True)

m.save(str(output_file))

print("\nMap created successfully!")
print("Total displayed polygons:", len(map_gdf))
print("Map saved at:", output_file.resolve())
