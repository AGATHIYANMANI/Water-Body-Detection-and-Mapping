
from pathlib import Path

import numpy as np
import rasterio
import matplotlib.pyplot as plt

# --------------------------------
# 1. Set input and output folders
# --------------------------------

data_folder = Path("data/landsat/scene_1")
output_folder = Path("outputs")
output_folder.mkdir(parents=True, exist_ok=True)

# Find Landsat band files
green_files = list(data_folder.glob("*_SR_B3.TIF"))
nir_files = list(data_folder.glob("*_SR_B5.TIF"))
qa_files = list(data_folder.glob("*_QA_PIXEL.TIF"))

if not green_files or not nir_files or not qa_files:
    raise FileNotFoundError(
        "Could not find B3, B5 or QA_PIXEL files. "
        "Check your filenames and folder."
    )

green_path = green_files[0]
nir_path = nir_files[0]
qa_path = qa_files[0]

print("Green band:", green_path.name)
print("NIR band:", nir_path.name)
print("QA band:", qa_path.name)

# --------------------------------
# 2. Read satellite bands
# --------------------------------

with rasterio.open(green_path) as green_src, \
     rasterio.open(nir_path) as nir_src, \
     rasterio.open(qa_path) as qa_src:

    # Check that all bands match
    if (green_src.shape != nir_src.shape or
            green_src.shape != qa_src.shape or
            green_src.transform != nir_src.transform or
            green_src.transform != qa_src.transform or
            green_src.crs != nir_src.crs or
            green_src.crs != qa_src.crs):
        raise ValueError(
            "The three rasters do not have matching grids. "
            "We need to align them before processing."
        )

    green_raw = green_src.read(1).astype("float32")
    nir_raw = nir_src.read(1).astype("float32")
    qa = qa_src.read(1)

    profile = green_src.profile.copy()
    green_nodata = green_src.nodata
    nir_nodata = nir_src.nodata

# --------------------------------
# 3. Apply Landsat reflectance scale
# --------------------------------

green = green_raw * 0.0000275 - 0.2
nir = nir_raw * 0.0000275 - 0.2

# --------------------------------
# 4. Remove clouds and shadows
# --------------------------------

# QA_PIXEL bits:
# 0 = Fill
# 1 = Dilated cloud
# 2 = Cirrus
# 3 = Cloud
# 4 = Cloud shadow
# 5 = Snow

bad_bits = (1 << 0) | (1 << 1) | (1 << 2) | \
           (1 << 3) | (1 << 4) | (1 << 5)

cloud_mask = (qa & bad_bits) != 0

valid = ~cloud_mask

if green_nodata is not None:
    valid &= green_raw != green_nodata

if nir_nodata is not None:
    valid &= nir_raw != nir_nodata

# Remove invalid reflectance values
valid &= np.isfinite(green) & np.isfinite(nir)
valid &= (green >= 0) & (nir >= 0)

# --------------------------------
# 5. Calculate NDWI
# --------------------------------

denominator = green + nir

valid &= np.abs(denominator) > 1e-6

ndwi = np.full(green.shape, -9999, dtype="float32")

ndwi[valid] = (
    (green[valid] - nir[valid]) /
    denominator[valid]
)

print("NDWI calculation completed!")

# --------------------------------
# 6. Save NDWI raster
# --------------------------------

profile.update(
    dtype="float32",
    count=1,
    nodata=-9999,
    compress="lzw"
)

ndwi_path = output_folder / "NDWI.tif"

with rasterio.open(ndwi_path, "w", **profile) as dst:
    dst.write(ndwi, 1)

print("Saved:", ndwi_path)

# --------------------------------
# 7. Preliminary water classification
# --------------------------------

# Initial threshold for visual inspection
water = np.zeros(green.shape, dtype="uint8")
water[valid & (ndwi > 0)] = 1
water[~valid] = 255

water_profile = profile.copy()
water_profile.update(
    dtype="uint8",
    nodata=255
)

water_path = output_folder / "water_mask.tif"

with rasterio.open(water_path, "w", **water_profile) as dst:
    dst.write(water, 1)

print("Saved:", water_path)

# --------------------------------
# 8. Display NDWI map
# --------------------------------

display_ndwi = np.where(valid, ndwi, np.nan)

plt.figure(figsize=(10, 8))
plt.imshow(
    display_ndwi,
    cmap="RdYlBu",
    vmin=-1,
    vmax=1
)
plt.colorbar(label="NDWI")
plt.title("Landsat NDWI Water Detection")
plt.axis("off")
plt.tight_layout()
plt.savefig(output_folder / "NDWI_map.png", dpi=300)
plt.show()

print("All processing completed successfully!")
