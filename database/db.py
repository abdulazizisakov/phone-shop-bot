import json


def read_data(filename: str) -> list:
    open_file = open(f"data/{filename}", "r")
    data = json.loads(open_file.read())
    open_file.close()

    return data


def write_data(filename: str, data: list) -> None:
    open_file = open(f"data/{filename}", "w")

    data_str = json.dumps(data, indent=4)
    open_file.write(data_str)

    open_file.close()
