# Data Information

The data used in this project comes from NOAA
nClimGrid-Daily.

Data access:
https://www.ncei.noaa.gov/thredds/catalog/nclimgrid-daily/catalog.html

The dataset contains daily temperature data.

This project uses:

- tavg: Daily average temperature
- tmax: Daily maximum temperature

Both variables are measured in degrees Celsius.

The data covers June, July, and August from 1995
to 2025 in the West Lafayette region.

There are 93 monthly files after spatial subsetting.

NetCDF data files are not uploaded to GitHub.

To obtain the data, run the following command
from the project root folder:

    python download_data.py