
import streamlit as st
import geopandas as gpd
import folium

from streamlit_folium import st_folium

st.set_page_config(
    page_title="District Selection",
    page_icon="🌊",
    layout="wide"
)

st.title("🌊 Tamil Nadu Water Body Mapping")

@st.cache_data
def load_districts():
    return gpd.read_file(
        "outputs/tamil_nadu_districts.gpkg"
    )

districts = load_districts()

district_names = sorted(
    districts["DISTRICT"].unique()
)

st.sidebar.header("Study Area Selection")

st.sidebar.selectbox(
    "Select State",
    ["Tamil Nadu"]
)

selected_district = st.sidebar.selectbox(
    "Select District",
    district_names
)

method = st.sidebar.radio(
    "Detection Method",
    ["NDWI", "MNDWI"]
)

# Select district boundary
selected = districts[
    districts["DISTRICT"] == selected_district
].copy()

# Calculate district area
projected = selected.to_crs(
    selected.estimate_utm_crs()
)

area = projected.geometry.union_all().area / 1000000

# Display information
col1, col2, col3 = st.columns(3)

col1.metric("Selected District", selected_district)
col2.metric("District Area", f"{area:.2f} km²")
col3.metric("Detection Method", method)

# Create satellite map
minx, miny, maxx, maxy = selected.total_bounds

m = folium.Map(
    location=[
        (miny + maxy) / 2,
        (minx + maxx) / 2
    ],
    zoom_start=10,
    tiles=None
)

folium.TileLayer(
    tiles=(
        "https://server.arcgisonline.com/"
        "ArcGIS/rest/services/World_Imagery/"
        "MapServer/tile/{z}/{y}/{x}"
    ),
    attr="Esri World Imagery",
    name="Satellite Imagery"
).add_to(m)

# Display selected district
folium.GeoJson(
    selected[["DISTRICT", "geometry"]],
    name="District Boundary",
    style_function=lambda feature: {
        "color": "yellow",
        "weight": 3,
        "fillOpacity": 0.05
    },
    tooltip=folium.GeoJsonTooltip(
        fields=["DISTRICT"],
        aliases=["District:"]
    )
).add_to(m)

folium.LayerControl().add_to(m)

m.fit_bounds([
    [miny, minx],
    [maxy, maxx]
])

st.subheader("Selected District Satellite Map")

st_folium(
    m,
    width=1200,
    height=600,
    returned_objects=[]
)

st.info(
    "District selected successfully. "
    "Water detection requires Landsat imagery "
    "covering this district."
)
