# 🌊 Water Body Detection and Mapping Using Python and GIS

## 1. Project Overview

Water bodies such as lakes, ponds, rivers, reservoirs, and tanks are important natural resources. Monitoring and mapping these water bodies is essential for water resource management, environmental monitoring, agricultural planning, and sustainable development.

This project focuses on detecting, extracting, analyzing, and mapping water bodies using satellite imagery and Python-based Geographic Information System (GIS) techniques.

Landsat 8 and Landsat 9 satellite imagery obtained from the United States Geological Survey (USGS) EarthExplorer is used as the primary data source. The Normalized Difference Water Index (NDWI) is applied to identify potential water-covered areas.

Python libraries are used for satellite image processing, water body extraction, area calculation, statistical analysis, and interactive map generation.

## 2. Project Objectives

The main objectives of this project are:

- To obtain satellite imagery from USGS EarthExplorer.
- To process Landsat 8/9 satellite data using Python.
- To calculate the Normalized Difference Water Index (NDWI).
- To identify and classify potential water bodies.
- To convert detected water pixels into polygon features.
- To calculate the area of individual water bodies.
- To perform statistical analysis of extracted water bodies.
- To generate thematic maps and interactive web maps.
- To support water resource monitoring and geographical analysis.

## 3. Study Area

The project uses a selected geographical study area for water body detection and mapping.

The study area is analyzed using Landsat satellite imagery. The extracted water bodies are represented as geographical features and can be visualized through GIS maps.

*Note: Add your selected district or study area name here.*

## 4. Data Sources

The primary satellite data source is:

**USGS EarthExplorer**

Website: https://earthexplorer.usgs.gov/

### Satellite Data Used

- Satellite: Landsat 8 / Landsat 9
- Data Collection: Landsat Collection 2
- Processing Level: Level-2 Surface Reflectance
- Green Band: Band 3 (SR_B3)
- Near Infrared Band: Band 5 (SR_B5)
- Quality Assessment: QA_PIXEL

The Green and Near Infrared bands are used for NDWI calculation. The quality assessment band helps identify unwanted pixels such as clouds and cloud shadows.

## 5. Methodology

The project follows these major processing steps:

### Step 1: Satellite Data Collection

Landsat 8/9 satellite imagery is downloaded from USGS EarthExplorer for the selected study area.

### Step 2: Image Preprocessing

The downloaded satellite data is extracted and organized. The required Green and Near Infrared bands are selected for further analysis.

Surface reflectance scaling and quality assessment masking are applied during processing.

### Step 3: NDWI Calculation

The Normalized Difference Water Index is calculated using the Green and Near Infrared bands.

**NDWI Formula:**

NDWI = (Green - NIR) / (Green + NIR)

Where:
- Green represents the Green band (Band 3).
- NIR represents the Near Infrared band (Band 5).

NDWI helps distinguish potential water-covered areas from surrounding land surfaces.

### Step 4: Water Body Detection

The calculated NDWI raster is classified using a selected threshold to identify potential water pixels.

Pixels satisfying the selected threshold are classified as water, while the remaining pixels are classified as non-water.

The initial threshold is used as a starting point and should be checked against the satellite imagery.

### Step 5: Polygon Extraction

The classified water raster is converted into vector polygon features.

This process creates geographical boundaries representing the detected water bodies.

### Step 6: Water Body Area Calculation

The extracted polygon features are used to calculate the area of individual water bodies.

A suitable projected coordinate reference system is used for area calculations.

### Step 7: Statistical Analysis

Statistical analysis is performed to understand the extracted water bodies.

The analysis can include:
- Total number of detected water bodies.
- Total water-covered area.
- Average water body area.
- Largest detected water body.
- Smallest detected water body.
- Distribution of water body areas.

### Step 8: Map Visualization

Static maps, charts, and interactive maps are generated to visualize the results.

Folium is used to create an interactive web map that allows users to explore the detected water body locations.

## 6. Technologies and Libraries Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Visual Studio Code | Development environment |
| Rasterio | Raster satellite image processing |
| GeoPandas | Geospatial vector data processing |
| NumPy | Numerical calculations |
| Matplotlib | Map and chart visualization |
| Shapely | Geometrical operations |
| PyProj | Coordinate reference system operations |
| Pandas | Data analysis and statistics |
| Folium | Interactive map creation |

## 7. Project Folder Structure

```text
Water_Body_Mapping/
│
├── data/
│   └── landsat/
│
├── outputs/
│   ├── NDWI.tif
│   ├── water_mask.tif
│   ├── water_bodies.gpkg
│   ├── clean_water_bodies.gpkg
│   ├── water_body_statistics.csv
│   └── water_body_area_chart.png
│
├── maps/
│   ├── water_body_map.html
│   └── final_water_body_map.html
│
├── main.py
├── area_analysis.py
├── clean_water_bodies.py
├── final_map.py
├── interactive_map.py
├── visualization.py
├── requirements.txt
├── .gitignore
└── README.md
```

*The folder structure above illustrates the main project components. Your actual files may vary.*

## 8. Project Outputs

The project generates several outputs:

- NDWI raster image showing the water index values.
- Classified water mask identifying potential water pixels.
- Water body polygon dataset in GeoPackage format.
- CSV files containing water body area information and statistics.
- Charts representing the distribution of water body areas.
- Interactive HTML maps showing the detected water bodies.

## 9. Installation and Setup

### Prerequisites

- Python 3.11 or compatible version.
- Visual Studio Code.
- Git.
- Landsat 8/9 satellite data downloaded from USGS EarthExplorer.

### Install Required Libraries

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd Water_Body_Mapping
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Place the downloaded Landsat data in the appropriate folder under `data/landsat/` before running the processing scripts.

## 10. How to Run the Project

1. Open the project folder in Visual Studio Code.
2. Activate the Python virtual environment.
3. Install the required Python libraries.
4. Download and organize the required Landsat satellite data.
5. Run the appropriate Python processing scripts.
6. Generate the NDWI raster and water classification.
7. Perform polygon extraction and area analysis.
8. Generate the final maps and statistical outputs.

## 11. Applications

This project can support:

- Surface water resource monitoring.
- Lake and pond mapping.
- Environmental monitoring.
- Agricultural water resource assessment.
- Geographic information system studies.
- Remote sensing research.
- Water resource planning and management.

## 12. Limitations

- Cloud cover and cloud shadows may affect water body detection.
- Dark surfaces and other land features may be incorrectly classified as water.
- Small water bodies may not always be detected accurately.
- Results can vary depending on the selected NDWI threshold and satellite image quality.
- Extracted water boundaries require visual validation before being treated as accurate measurements.

## 13. Future Improvements

Possible future improvements include:

- Testing additional water detection indices.
- Improving cloud and shadow removal.
- Comparing results from different satellite dates.
- Improving classification accuracy using machine learning.
- Developing a web-based GIS application.
- Monitoring changes in water body area over time.

## 14. Conclusion

This project demonstrates how remote sensing and Python-based GIS techniques can be combined to detect, extract, analyze, and map potential water bodies from Landsat satellite imagery.

The use of NDWI, raster processing, vector polygon extraction, area calculation, statistical analysis, and interactive mapping provides a workflow for studying surface water distribution.

The project can be further developed for multi-date water monitoring and improved water resource analysis.

## 15. Author

**Name:** Your Name

**Project Title:** Water Body Detection and Mapping Using Python and GIS

**Tools:** Python, Remote Sensing, GIS, Landsat 8/9

---

⭐ If you find this project useful, consider giving the repository a star!