import xarray as xr
import pandas as pd

file_path = r"data/raw/NOAA/dn_xrsf-l2-avg1m_g18_y2024_v2-2-1.nc"

print("Opening NOAA dataset...")
ds = xr.open_dataset(file_path)

print("Creating dataframe...")

df = pd.DataFrame({
    "time": ds["time"].values,
    "xrsa_flux": ds["xrsa_flux"].values,
    "xrsb_flux": ds["xrsb_flux"].values
})

print("Extracting Jan-Mar 2024 training data...")

train = df[
    (df["time"] >= "2024-01-01") &
    (df["time"] < "2024-04-01")
]

print("Extracting April 2024 testing data...")

test = df[
    (df["time"] >= "2024-04-01") &
    (df["time"] < "2024-05-01")
]

train.to_csv(
    "data/processed/train/train_jan_mar_2024.csv",
    index=False
)

test.to_csv(
    "data/processed/test/test_apr_2024.csv",
    index=False
)

print("\nSUCCESS!")
print("Training rows:", len(train))
print("Testing rows:", len(test))