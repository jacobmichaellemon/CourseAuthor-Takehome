def transform_and_filter(input):
    sortedDragonItems = [item.upper() for item in input if "dragon" in item]
    return sortedDragonItems