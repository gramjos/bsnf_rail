"""
Step 1: Read GeoPackage data using GeoPandas
"""

import geopandas as gpd
from pathlib import Path

# Define the path to the GeoPackage file
gpkg_path = Path("data/NTAD_North_American_Rail_Network_Lines_BNSF_-5675112495444222129.gpkg")

# Read the GeoPackage
print(f"Reading GeoPackage from: {gpkg_path}")
gdf = gpd.read_file(gpkg_path)

# Display basic information about the data
print("\n=== GeoDataFrame Info ===")
print(f"Number of features: {len(gdf)}")
print(f"\nCoordinate Reference System (CRS): {gdf.crs}")
print(f"\nColumn names: {list(gdf.columns)}")
print(f"\nGeometry type(s): {gdf.geometry.geom_type.unique()}")

# Show the first few rows
print("\n=== First 5 rows ===")
print(gdf.head())

# Show basic statistics about the geometry
print("\n=== Geometry bounds ===")
print(f"Total bounds (minx, miny, maxx, maxy): {gdf.total_bounds}")
