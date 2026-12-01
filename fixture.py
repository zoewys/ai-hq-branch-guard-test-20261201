def weighted_checksum(values):
    return sum((index + 1) * value for index, value in enumerate(values)) % 97
