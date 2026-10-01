import xarray as xr

file_path = r"data/raw/NOAA/dn_xrsf-l2-avg1m_g18_y2024_v2-2-1.nc"

ds = xr.open_dataset(file_path)

print(ds)