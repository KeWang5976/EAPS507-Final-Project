def regional_mean(data):
    """Calculate the average temperature across the region."""

    result = data.mean(dim=["lat", "lon"])

    return result


def annual_mean(data):
    """Calculate the average summer temperature for each year."""

    yearly_data = data.groupby("time.year")

    result = yearly_data.mean(dim="time")

    return result


def count_hot_days(data, threshold=35):
    """Count hot days in each year."""

    if threshold < 0:
        raise ValueError("Threshold must be non-negative")

    hot_days = data >= threshold

    yearly_data = hot_days.groupby("time.year")

    result = yearly_data.sum(dim="time")

    return result