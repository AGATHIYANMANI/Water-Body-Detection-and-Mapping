
from pathlib import Path

import numpy as np
import rasterio
import geopandas as gpd
import matplotlib.pyplot as plt

from rasterio.mask import mask

# Input and output folders
data = Path("data/landsat/scene_1")
output = Path("outputs")
output.mkdir(exist_ok=True)

print("Finding satellite bands...", flush=True)

green_path = next(data.glob("*_SR_B3.TIF"))
swir_path = next(data.glob("*_SR_B6.TIF"))
qa_path = next(data.glob("*_QA_PIXEL.TIF"))

# Load district boundary
district = gpd.read_file("outputs/study_area.gpkg")

print("Reading and clipping satellite images...", flush=True)

with rasterio.open(green_path) as src:
    district = district.to_crs(src.crs)
    geometries = list(district.geometry)

    green_raw, transform = mask(
        src, geometries, crop=True, filled=False
    )

    profile = src.profile.copy()
    original_grid = (src.shape, src.transform, src.crs)

with rasterio.open(swir_path) as src:
    if (src.shape, src.transform, src.crs) != original_grid:
        raise ValueError("SWIR band grid does not match!")

    swir_raw, _ = mask(
        src, geometries, crop=True, filled=False
    )

with rasterio.open(qa_path) as src:
    if (src.shape, src.transform, src.crs) != original_grid:
        raise ValueError("QA band grid does not match!")

    qa_raw, _ = mask(
        src, geometries, crop=True, filled=False
    )

# Identify valid pixels
valid = (
    ~np.ma.getmaskarray(green_raw[0]) &
    ~np.ma.getmaskarray(swir_raw[0]) &
    ~np.ma.getmaskarray(qa_raw[0])
)

# Apply Landsat reflectance scaling
green = green_raw[0].data.astype("float32")
swir = swir_raw[0].data.astype("float32")

green = green * 0.0000275 - 0.2
swir = swir * 0.0000275 - 0.2

qa = qa_raw[0].data

# Remove clouds, shadows, snow and fill pixels
bad_bits = 63
valid &= (qa & bad_bits) == 0

valid &= (green >= 0) & (swir >= 0)

# Calculate MNDWI
print("Calculating MNDWI...", flush=True)

denominator = green + swir
valid &= denominator > 1e-6

mndwi = np.full(green.shape, -9999, dtype="float32")

mndwi[valid] = (
    (green[valid] - swir[valid]) /
    denominator[valid]
)

# Save MNDWI raster
profile.update(
    driver="GTiff",
    height=mndwi.shape[0],
    width=mndwi.shape[1],
    transform=transform,
    count=1,
    dtype="float32",
    nodata=-9999,
    compress="lzw"
)

with rasterio.open(
    output / "MNDWI.tif", "w", **profile
) as dst:
    dst.write(mndwi, 1)

# Classify water
threshold = 0.0

water = np.full(mndwi.shape, 255, dtype="uint8")
water[valid] = 0
water[valid & (mndwi > threshold)] = 1

profile.update(dtype="uint8", nodata=255)

with rasterio.open(
    output / "MNDWI_water_mask.tif", "w", **profile
) as dst:
    dst.write(water, 1)

# Visualize MNDWI
display = np.where(valid, mndwi, np.nan)

plt.figure(figsize=(10, 8))
plt.imshow(display, cmap="RdYlBu", vmin=-1, vmax=1)
plt.colorbar(label="MNDWI")
plt.title("District Water Detection Using MNDWI")
plt.axis("off")
plt.tight_layout()

plt.savefig(
    output / "MNDWI_map.png",
    dpi=300
)

print("MNDWI processing completed successfully!")
print("Valid pixels:", np.count_nonzero(valid))
print("Detected water pixels:", np.count_nonzero(water == 1))

plt.show()
