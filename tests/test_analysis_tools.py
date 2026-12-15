import sys
import pytest
import xarray as xr
import pandas as pd

sys.path.append("src")

from analysis_tools import regional_mean
from analysis_tools import annual_mean
from analysis_tools import count_hot_days


# Normal test
def test_annual_mean():

    dates = pd.date_range("2020-06-01", periods=3)
    temperatures = [20, 25, 30]

    data = xr.DataArray(
        temperatures,
        dims=["time"],
        coords={"time": dates}
    )

    result = annual_mean(data)

    assert result.item() == 25


# Error test
def test_invalid_threshold():

    with pytest.raises(ValueError):
        count_hot_days(None, threshold=-5)


# Vectorized test
def test_regional_mean():

    temperatures = [
        [[20, 22], [24, 26]],
        [[30, 32], [34, 36]]
    ]

    data = xr.DataArray(
        temperatures,
        dims=["time", "lat", "lon"]
    )

    result = regional_mean(data)

    assert result.values[0] == 23
    assert result.values[1] == 33