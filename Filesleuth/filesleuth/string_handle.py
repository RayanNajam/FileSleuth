lazy import re

def string_reading(file):
    with open(file, "rb") as f:
        data = f.read()

    # Find sequences of at least 4 readable ASCII characters
    strings = re.findall(rb"[\x20-\x7E]{4,}", data)

    read_strings = len(strings)

    return read_strings
