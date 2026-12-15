# Summer Temperature Changes in West Lafayette (1995-2025)

## Project Overview

This project studies summer temperature changes in the
West Lafayette region from 1995 to 2025 using Python
and xarray.

## Research Question

How have summer temperatures changed in West Lafayette
from 1995 to 2025?

## Data

- Source: NOAA nClimGrid-Daily
- Years: 1995-2025
- Months: June, July, and August
- Latitude: 40 to 41 degrees
- Longitude: -87.5 to -86.5 degrees
- Variables: tavg and tmax
- Units: degrees Celsius
- Spatial resolution: approximately 5 km
- Temporal resolution: daily

Data source:
https://www.ncei.noaa.gov/products/land-based-station/nclimgrid-daily

## Project Files

- download_data.py: Download and subset the data.
- notebooks/: Main data analysis notebook.
- src/: Functions used in the analysis.
- tests/: Unit tests for the functions.
- figures/: Three scientific figures.
- data/: Regional temperature data.

## How to Run

1. Install the required packages.

       python -m pip install -r requirements.txt

2. Download the data.

       python download_data.py

3. Run the tests.

       python -m pytest tests

4. Open notebooks/final_analysis.ipynb in VS Code
   and run all cells with the working directory set
   to the notebooks folder.

Run commands in steps 1-3 from the project root folder.

## Main Results

Summer temperatures vary from year to year.
There is no clear increasing trend in the figures.
Most years have few or no hot days under the
selected definition.
