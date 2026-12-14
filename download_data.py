import urllib.request
import xarray as xr
import os

# Download summer data from 1995 to 2025
for year in range(1995, 2026):
    for month in ["06", "07", "08"]:

        date = str(year) + month
        print(date)

        # Download data
        url = f"https://www.ncei.noaa.gov/thredds/fileServer/nclimgrid-daily/{year}/ncdd-{date}-grd-scaled.nc"

        file = f"data/{date}.nc"
        region_file = f"data/region_{date}.nc"

        if os.path.exists(region_file):
            continue

        if not os.path.exists(file):
            urllib.request.urlretrieve(url, file)

        # Read data
        ds = xr.open_dataset(file)

        # Select the study region
        region = ds.sel(lat=slice(40, 41),
                        lon=slice(-87.5, -86.5))

        # Select temperature variables
        region = region[["tavg", "tmax"]]

        # Save data
        region.to_netcdf(region_file)

        ds.close()
        os.remove(file)
print("Done")