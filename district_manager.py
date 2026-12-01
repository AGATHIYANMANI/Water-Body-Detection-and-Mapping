
import geopandas as gpd
from pathlib import Path

BOUNDARY_PATH = (
    "data/boundaries/District_Boundary_2D.shp"
)

print("Loading district boundaries...")

districts = gpd.read_file(BOUNDARY_PATH)

# Select Tamil Nadu
tamil_nadu = districts[
    districts["STATE_UT"].str.strip().str.upper()
    == "TAMIL NADU"
].copy()

if tamil_nadu.empty:
    raise ValueError("Tamil Nadu districts not found!")

# Convert to geographic coordinates
tamil_nadu = tamil_nadu.to_crs(epsg=4326)

# Create output folder
Path("outputs").mkdir(exist_ok=True)

# Save Tamil Nadu district boundaries
tamil_nadu.to_file(
    "outputs/tamil_nadu_districts.gpkg",
    driver="GPKG"
)

print("\nAvailable districts:")

for name in sorted(tamil_nadu["DISTRICT"].unique()):
    print(name)

print("\nTotal districts:",
      tamil_nadu["DISTRICT"].nunique())

print("\nDistrict data saved successfully!")
