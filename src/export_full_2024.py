import xarray as xr
import pandas as pd

file_path = r"data/raw/NOAA/dn_xrsf-l2-avg1m_g18_y2024_v2-2-1.nc"

ds = xr.open_dataset(file_path)

df = pd.DataFrame({
    "time": ds["time"].values,
    "xrsa_flux": ds["xrsa_flux"].values,
    "xrsb_flux": ds["xrsb_flux"].values
})

df.to_csv(
    "data/processed/noaa_2024_full.csv",
    index=False
)

print("Rows:", len(df))