def write_file(filename, data):
    with open(filename, "w") as f:
        f.writelines(data)
