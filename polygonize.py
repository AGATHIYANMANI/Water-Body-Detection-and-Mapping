
import rasterio
import geopandas as gpd

from rasterio.features import shapes
from shapely.geometry import shape
from pathlib import Path

# Input and output paths
raster_path = "outputs/water_mask.tif"
output_folder = Path("outputs")
output_folder.mkdir(exist_ok=True)

# Read water classification raster
with rasterio.open(raster_path) as src:
    water = src.read(1)
    transform = src.transform
    raster_crs = src.crs

    # Select only water pixels (value = 1)
    water_mask = water == 1

    # Convert connected water pixels into polygons
    results = shapes(
        water,
        mask=water_mask,
        transform=transform,
        connectivity=8
    )

    geometries = []
    for geom, value in results:
        if value == 1:
            geometries.append(shape(geom))

# Create GeoDataFrame
gdf = gpd.GeoDataFrame(
    geometry=geometries,
    crs=raster_crs
)

# Reproject to a suitable local projected CRS
# for accurate area calculation
projected_crs = gdf.estimate_utm_crs()
if projected_crs is None:
    raise ValueError("Could not determine a suitable UTM CRS.")

gdf = gdf.to_crs(projected_crs)

# Calculate areas
gdf["area_m2"] = gdf.geometry.area
gdf["area_hectares"] = gdf["area_m2"] / 10000

# Save vector output
output_path = output_folder / "water_bodies.gpkg"

gdf.to_file(
    output_path,
    driver="GPKG"
)

print("Polygon conversion completed!")
print("Number of water polygons:", len(gdf))
print("Saved file:", output_path)
print("Area calculations completed!")
