def find_errors(input):
    errors = []
    for index, value in enumerate(input, start=1):
        if "ERROR" in value:
            errors.append((index, value))
    return errors