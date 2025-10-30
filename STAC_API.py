import json, numpy as np, geopandas as gpd
from shapely.geometry import box, shape, mapping
from datetime import date, timedelta
from pystac_client import Client
import planetary_computer as pc
import stackstac, xarray as xr, rioxarray, rasterio.features
import folium

# AOI: Perth bbox (lon/lat)
PERTH_BBOX = (115.50, -32.40, 116.20, -31.50)
aoi = box(*PERTH_BBOX)

# Date range: last 14 days (explicit interval, not "P14D")
end = date.today()
start = end - timedelta(days=5)
dt_range = f"{start.isoformat()}/{end.isoformat()}"

search = Client.open("https://planetarycomputer.microsoft.com/api/stac/v1").search(
    collections=["sentinel-2-l2a"],
    intersects=mapping(aoi),
    datetime=dt_range,
    query={"eo:cloud_cover": {"lt": 40}},
    sortby=[{"field":"properties.datetime","direction":"desc"}],
)
items_list = list(search.get_items())
if not items_list:
    raise RuntimeError("No S2 L2A items found. Try extending the date window or raising max cloud %.")

items_list
