
import geopandas as gpd
import matplotlib.pyplot as plt

# Read water body polygons
gdf = gpd.read_file("outputs/water_bodies.gpkg")

# Convert to a suitable projected CRS
gdf = gdf.to_crs(gdf.estimate_utm_crs())

# Calculate area in hectares
gdf["area_hectares"] = gdf.geometry.area / 10000

# Sort largest to smallest
gdf = gdf.sort_values(
    "area_hectares",
    ascending=False
).reset_index(drop=True)

# Create water body chart
plt.figure(figsize=(12, 6))

plt.bar(
    range(1, len(gdf) + 1),
    gdf["area_hectares"]
)

plt.xlabel("Water Body Number")
plt.ylabel("Area (Hectares)")
plt.title("Area Distribution of Detected Water Bodies")

plt.tight_layout()
plt.savefig(
    "outputs/water_body_area_chart.png",
    dpi=300
)

plt.show()

print("Water body chart created successfully!")
