def append_file(filename, data):
    with open(filename, "a") as f:
        f.writelines(data)
