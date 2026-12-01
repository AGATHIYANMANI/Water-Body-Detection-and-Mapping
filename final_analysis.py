
import geopandas as gpd
import pandas as pd
from pathlib import Path

print("Loading district and water data...")

# Load clipped water bodies
water = gpd.read_file(
    "outputs/clipped_water_bodies.gpkg"
)

# Load district boundary
district = gpd.read_file(
    "outputs/study_area.gpkg"
)

if water.empty:
    raise ValueError("No water polygons found!")

# Use the same projected CRS
crs = district.estimate_utm_crs()

water = water.to_crs(crs)
district = district.to_crs(crs)

# Calculate water body areas
water["area_m2"] = water.geometry.area
water["area_hectares"] = water["area_m2"] / 10000
water["area_km2"] = water["area_m2"] / 1000000

# Calculate district area
district_area = district.geometry.union_all().area / 1000000

# Calculate detected water area
water_area = water["area_km2"].sum()

water_percentage = (water_area / district_area) * 100

# Generate summary
stats = pd.DataFrame({
    "Metric": [
        "Detected water polygons",
        "District area (km2)",
        "Detected water area (km2)",
        "Detected water area (hectares)",
        "Detected district water coverage (%)",
        "Largest polygon (hectares)",
        "Smallest polygon (hectares)",
        "Average polygon area (hectares)"
    ],
    "Value": [
        len(water),
        district_area,
        water_area,
        water["area_hectares"].sum(),
        water_percentage,
        water["area_hectares"].max(),
        water["area_hectares"].min(),
        water["area_hectares"].mean()
    ]
})

stats["Value"] = stats["Value"].round(3)

Path("outputs").mkdir(exist_ok=True)

stats.to_csv(
    "outputs/final_statistics.csv",
    index=False
)

water.drop(columns="geometry").to_csv(
    "outputs/final_water_details.csv",
    index=False
)

print("\nDISTRICT WATER BODY ANALYSIS")
print(stats.to_string(index=False))

print("\nAnalysis completed successfully!")
