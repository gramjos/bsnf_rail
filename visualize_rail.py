"""
Simple visualization of BNSF rail network geometry
"""

import geopandas as gpd
import matplotlib.pyplot as plt
from pathlib import Path

# Read the GeoPackage
gpkg_path = Path("data/NTAD_North_American_Rail_Network_Lines_BNSF_-5675112495444222129.gpkg")
print(f"Reading GeoPackage from: {gpkg_path}")
gdf = gpd.read_file(gpkg_path)

# Basic info
print(f"\n✓ Loaded {len(gdf)} features")
print(f"  CRS: {gdf.crs}")
print(f"  Geometry type: {gdf.geometry.geom_type.unique()}")

# Create a simple plot
fig, ax = plt.subplots(figsize=(12, 10))

# Plot the rail lines
gdf.plot(ax=ax, color='darkblue', linewidth=0.8, alpha=0.7)

# Styling
ax.set_title('BNSF Rail Network', fontsize=16, fontweight='bold')
ax.set_xlabel('Longitude', fontsize=12)
ax.set_ylabel('Latitude', fontsize=12)
ax.grid(True, alpha=0.3, linestyle='--')

# Tight layout
plt.tight_layout()

# Save the figure
output_path = Path("rail_network_map.png")
plt.savefig(output_path, dpi=150, bbox_inches='tight')
print(f"\n✓ Visualization saved to: {output_path}")

# Show the plot
plt.show()
