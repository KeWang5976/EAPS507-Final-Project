import urllib.request
import xarray as xr
import os

# Study period
years = range(1995, 2026)
months = ["06", "07", "08"]

# Study region
south = 40
north = 41
west = -87.5
east = -86.5

# Temperature variables
variables = ["tavg", "tmax"]

# Data source
base_url = "https://www.ncei.noaa.gov/thredds/fileServer/nclimgrid-daily/"

for year in years:
    for month in months:

        date = str(year) + month
        print(date)

        # Create file name and URL
        file_name = "ncdd-" + date + "-grd-scaled.nc"
        url = base_url + str(year) + "/" + file_name

        # Local files
        file = "data/" + date + ".nc"
        region_file = "data/region_" + date + ".nc"

        # Skip existing regional data
        if os.path.exists(region_file):
            continue

        # Download data
        if not os.path.exists(file):
            urllib.request.urlretrieve(url, file)

        # Open data
        ds = xr.open_dataset(file)

        # Select the study region
        region = ds.sel(
            lat=slice(south, north),
            lon=slice(west, east)
        )

        # Select variables
        region = region[variables]

        # Save regional data
        region.to_netcdf(region_file)

        # Close and remove original data
        ds.close()
        os.remove(file)

print("Done")
