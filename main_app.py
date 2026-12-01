
import streamlit as st

# Configure the main application
st.set_page_config(
    page_title="Water Body Detection and Mapping",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Define application pages
dashboard = st.Page(
    "app.py",
    title="Water Analysis Dashboard",
    icon="📊",
    default=True
)

district = st.Page(
    "district_selector.py",
    title="District Selection",
    icon="🗺️"
)

detection = st.Page(
    "automatic_detection.py",
    title="Automatic Water Detection",
    icon="🌊"
)

about = st.Page(
    "about_project.py",
    title="About Project",
    icon="ℹ️"
)

# Create navigation menu
navigation = st.navigation({
    "Dashboard": [dashboard],
    "GIS Tools": [district, detection],
    "Information": [about]
})

# Display selected page
navigation.run()
