# BNSF Rail Network Analysis

Spatial analysis of BNSF rail network using Python + GeoPandas.

## Scripts

### Python data wrangling and Exploratory Analysis

| Script               | Description                     | Lines |
| :------------------- | :------------------------------ | :---- |
| `read_geopackage.py` | Load and inspect data           | 28    |
| `visualize_rail.py`  | Static matplotlib map           | 40    |
| `interactive_map.py` | Folium web map with USA basemap | 53    |

### Web Viewer

| Script       | Description                 | Lines |
| :----------- | :-------------------------- | :---- |
| `index.html` | Web map viewer              | 79    |
| `app.js`     | Map logic and interactivity | 172   |
| `styles.css` | Visual styling              | 162   |
| `server.js`  | Node.js HTTP server         | 47    |

## Setup

Requires [uv](https://github.com/astral-sh/uv)

# Setup environment with

```shell
uv pip install geopandas matplotlib folium
```

# Run scripts

```shell
uv run python file.py
```

## Data

**Source**: [NTAD (National Transportation Atlas Database) - North American Rail Network Lines, BNSF subset](https://geodata.bts.gov/datasets/usdot::north-american-rail-network-lines-bnsf-view/about)

```quotation
This dataset is a subset of the NARN Rail Lines dataset that show the ownership and trackage rights for the Class I railroad Burlington Northern and Santa Fe (BNSF).
```

[Source - Data.gov](https://catalog.data.gov/dataset/north-american-rail-network-lines-bnsf-view)

**Format**: GeoPackage (`.gpkg`) _vector_
**Features**: 21,004 rail line segments  
**CRS**: EPSG:4326 (WGS 84, decimal degrees)
