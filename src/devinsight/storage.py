"""Reading issue records from a JSON file."""
import json


class DataFileError(Exception):
    """Raised when the data file cannot be read or has the wrong shape."""


def read_records(path):
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        raise DataFileError(f"file not found: {path}") from None
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        raise DataFileError(f"cannot read {path}: {error}") from None
    if not isinstance(data, list):
        raise DataFileError("the file must contain a list of records")
    return data
