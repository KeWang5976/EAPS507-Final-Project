#Calculate the average temperature across the region.
def regional_mean(data):

    result = data.mean(dim=["lat", "lon"])

    return result

#Calculate the average summer temperature for each year.
def annual_mean(data):

    yearly_data = data.groupby("time.year")

    result = yearly_data.mean(dim="time")

    return result

 #Count hot days in each year.
def count_hot_days(data, threshold=35):

    if threshold < 0:
        raise ValueError("Threshold must be non-negative")

    hot_days = data >= threshold

    yearly_data = hot_days.groupby("time.year")

    result = yearly_data.sum(dim="time")

    return result